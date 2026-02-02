from django.contrib import admin
from .models import Position, Candidate, Voter, Vote, ElectionSettings


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ['name', 'max_vote', 'priority', 'created_at']
    list_editable = ['max_vote', 'priority']
    search_fields = ['name']
    ordering = ['priority', 'name']


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['fullname', 'position', 'get_vote_count', 'created_at']
    list_filter = ['position']
    search_fields = ['fullname']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'get_email', 'phone', 'has_voted', 'voted_at']
    list_filter = ['has_voted', 'voted_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'user__email']
    readonly_fields = ['has_voted', 'voted_at', 'created_at']

    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Full Name'

    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['get_voter_name', 'position', 'candidate', 'created_at']
    list_filter = ['position', 'created_at']
    search_fields = ['voter__user__username', 'candidate__fullname']
    readonly_fields = ['voter', 'position', 'candidate', 'created_at']

    def get_voter_name(self, obj):
        return obj.voter.user.get_full_name()
    get_voter_name.short_description = 'Voter'

    def has_add_permission(self, request):
        return False


@admin.register(ElectionSettings)
class ElectionSettingsAdmin(admin.ModelAdmin):
    list_display = ['election_title', 'election_active', 'allow_revote', 'show_results_before_end']
    
    def has_add_permission(self, request):
        # Only allow one settings instance
        return not ElectionSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False
