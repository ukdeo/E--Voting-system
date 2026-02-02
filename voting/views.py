from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Q
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from django.db import transaction
from .models import Position, Candidate, Voter, Vote, ElectionSettings
from .forms import VoterRegistrationForm, PositionForm, CandidateForm, VoterUpdateForm
import json


def is_admin(user):
    """Check if user is admin"""
    return user.is_staff or user.is_superuser


# ========== Public Views ==========

def home(request):
    """Landing page"""
    settings = ElectionSettings.get_settings()
    context = {
        'settings': settings,
        'positions_count': Position.objects.count(),
        'candidates_count': Candidate.objects.count(),
        'voters_count': Voter.objects.count(),
    }
    return render(request, 'voting/home.html', context)


def voter_register(request):
    """Voter registration view"""
    if request.user.is_authenticated:
        return redirect('voter_dashboard')
    
    if request.method == 'POST':
        form = VoterRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create voter profile
            Voter.objects.create(
                user=user,
                phone=form.cleaned_data.get('phone', '')
            )
            messages.success(request, 'Registration successful! You can now login.')
            return redirect('login')
    else:
        form = VoterRegistrationForm()
    
    return render(request, 'voting/register.html', {'form': form})


def user_login(request):
    """Login view"""
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin:index')
        return redirect('voter_dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin:index')
            return redirect('voter_dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'voting/login.html')


def user_logout(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully')
    return redirect('home')


# ========== Voter Views ==========

@login_required
def voter_dashboard(request):
    """Voter dashboard"""
    if request.user.is_staff:
        return redirect('admin:index')
    
    voter = get_object_or_404(Voter, user=request.user)
    settings = ElectionSettings.get_settings()
    
    context = {
        'voter': voter,
        'settings': settings,
        'has_voted': voter.has_voted,
    }
    return render(request, 'voting/voter_dashboard.html', context)


@login_required
def cast_vote(request):
    """Voting page"""
    if request.user.is_staff:
        return redirect('admin:index')
    
    voter = get_object_or_404(Voter, user=request.user)
    settings = ElectionSettings.get_settings()
    
    # Check if voting is open
    if not settings.election_active:
        messages.error(request, 'Voting is currently closed')
        return redirect('voter_dashboard')
    
    # Check if already voted
    if voter.has_voted and not settings.allow_revote:
        messages.warning(request, 'You have already voted')
        return redirect('voter_dashboard')
    
    positions = Position.objects.prefetch_related('candidates').all()
    
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # If revoting is allowed, delete previous votes
                if voter.has_voted and settings.allow_revote:
                    Vote.objects.filter(voter=voter).delete()
                
                votes_cast = []
                for position in positions:
                    candidate_ids = request.POST.getlist(f'position_{position.id}')
                    
                    # Validate number of selections
                    if len(candidate_ids) > position.max_vote:
                        messages.error(
                            request,
                            f'You can only select {position.max_vote} candidate(s) for {position.name}'
                        )
                        return redirect('cast_vote')
                    
                    # Create votes
                    for candidate_id in candidate_ids:
                        candidate = get_object_or_404(Candidate, id=candidate_id, position=position)
                        vote = Vote.objects.create(
                            voter=voter,
                            position=position,
                            candidate=candidate
                        )
                        votes_cast.append(vote)
                
                # Mark voter as having voted
                voter.has_voted = True
                voter.voted_at = timezone.now()
                voter.save()
                
                messages.success(request, 'Your vote has been cast successfully!')
                return redirect('voter_dashboard')
        
        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')
            return redirect('cast_vote')
    
    context = {
        'positions': positions,
        'voter': voter,
        'settings': settings,
    }
    return render(request, 'voting/cast_vote.html', context)


@login_required
def view_results(request):
    """View election results"""
    settings = ElectionSettings.get_settings()
    
    # Check if results should be visible
    if not settings.show_results_before_end and not request.user.is_staff:
        voter = get_object_or_404(Voter, user=request.user)
        if not voter.has_voted:
            messages.warning(request, 'Results will be available after voting ends')
            return redirect('voter_dashboard')
    
    positions_results = []
    for position in Position.objects.all():
        candidates_data = []
        for candidate in position.candidates.all():
            vote_count = candidate.get_vote_count()
            candidates_data.append({
                'candidate': candidate,
                'votes': vote_count,
            })
        
        # Sort by votes descending
        candidates_data.sort(key=lambda x: x['votes'], reverse=True)
        
        positions_results.append({
            'position': position,
            'candidates': candidates_data,
            'total_votes': sum(c['votes'] for c in candidates_data),
        })
    
    context = {
        'positions_results': positions_results,
        'settings': settings,
    }
    return render(request, 'voting/results.html', context)


# ========== Admin Views ==========

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard with statistics"""
    positions_count = Position.objects.count()
    candidates_count = Candidate.objects.count()
    voters_count = Voter.objects.count()
    votes_count = Vote.objects.count()
    voted_voters_count = Voter.objects.filter(has_voted=True).count()
    
    # Get vote distribution by position
    positions_data = []
    for position in Position.objects.all():
        candidates_data = []
        for candidate in position.candidates.all():
            candidates_data.append({
                'name': candidate.fullname,
                'votes': candidate.get_vote_count()
            })
        positions_data.append({
            'position': position.name,
            'candidates': candidates_data
        })
    
    context = {
        'positions_count': positions_count,
        'candidates_count': candidates_count,
        'voters_count': voters_count,
        'votes_count': votes_count,
        'voted_voters_count': voted_voters_count,
        'positions_data': positions_data,
        'settings': ElectionSettings.get_settings(),
    }
    return render(request, 'voting/admin_dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def manage_positions(request):
    """Manage positions"""
    positions = Position.objects.all()
    
    if request.method == 'POST':
        form = PositionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Position created successfully')
            return redirect('manage_positions')
    else:
        form = PositionForm()
    
    context = {
        'positions': positions,
        'form': form,
    }
    return render(request, 'voting/manage_positions.html', context)


@login_required
@user_passes_test(is_admin)
def update_position(request, pk):
    """Update position"""
    position = get_object_or_404(Position, pk=pk)
    
    if request.method == 'POST':
        form = PositionForm(request.POST, instance=position)
        if form.is_valid():
            form.save()
            messages.success(request, 'Position updated successfully')
            return redirect('manage_positions')
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
@user_passes_test(is_admin)
def delete_position(request, pk):
    """Delete position"""
    position = get_object_or_404(Position, pk=pk)
    position.delete()
    messages.success(request, 'Position deleted successfully')
    return redirect('manage_positions')


@login_required
@user_passes_test(is_admin)
def manage_candidates(request):
    """Manage candidates"""
    candidates = Candidate.objects.select_related('position').all()
    
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Candidate added successfully')
            return redirect('manage_candidates')
    else:
        form = CandidateForm()
    
    context = {
        'candidates': candidates,
        'form': form,
    }
    return render(request, 'voting/manage_candidates.html', context)


@login_required
@user_passes_test(is_admin)
def update_candidate(request, pk):
    """Update candidate"""
    candidate = get_object_or_404(Candidate, pk=pk)
    
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES, instance=candidate)
        if form.is_valid():
            form.save()
            messages.success(request, 'Candidate updated successfully')
            return redirect('manage_candidates')
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
@user_passes_test(is_admin)
def delete_candidate(request, pk):
    """Delete candidate"""
    candidate = get_object_or_404(Candidate, pk=pk)
    candidate.delete()
    messages.success(request, 'Candidate deleted successfully')
    return redirect('manage_candidates')


@login_required
@user_passes_test(is_admin)
def manage_voters(request):
    """Manage voters"""
    voters = Voter.objects.select_related('user').all()
    
    context = {
        'voters': voters,
    }
    return render(request, 'voting/manage_voters.html', context)


@login_required
@user_passes_test(is_admin)
def reset_votes(request):
    """Reset all votes"""
    if request.method == 'POST':
        Vote.objects.all().delete()
        Voter.objects.all().update(has_voted=False, voted_at=None)
        messages.success(request, 'All votes have been reset')
    return redirect('admin:index')


@login_required
@user_passes_test(is_admin)
def toggle_voting(request):
    """Toggle voting status"""
    settings = ElectionSettings.get_settings()
    settings.election_active = not settings.election_active
    settings.save()
    
    status = 'opened' if settings.election_active else 'closed'
    messages.success(request, f'Voting has been {status}')
    return redirect('admin:index')
