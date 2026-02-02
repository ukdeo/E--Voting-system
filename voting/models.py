from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class Position(models.Model):
    """Electoral positions available for voting"""
    name = models.CharField(max_length=100, unique=True)
    max_vote = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        help_text="Maximum number of candidates a voter can select for this position"
    )
    priority = models.IntegerField(
        default=0,
        help_text="Display order on ballot (lower number = higher priority)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['priority', 'name']
        verbose_name = 'Position'
        verbose_name_plural = 'Positions'

    def __str__(self):
        return self.name


class Candidate(models.Model):
    """Candidates running for positions"""
    position = models.ForeignKey(Position, on_delete=models.CASCADE, related_name='candidates')
    fullname = models.CharField(max_length=200)
    bio = models.TextField(blank=True, help_text="Candidate biography")
    photo = models.ImageField(upload_to='candidates/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['position__priority', 'fullname']
        verbose_name = 'Candidate'
        verbose_name_plural = 'Candidates'
        unique_together = ['position', 'fullname']

    def __str__(self):
        return f"{self.fullname} - {self.position.name}"

    def get_vote_count(self):
        """Returns the number of votes for this candidate"""
        return self.votes.count()


class Voter(models.Model):
    """Extended user profile for voters"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='voter_profile')
    phone = models.CharField(max_length=20, blank=True)
    has_voted = models.BooleanField(default=False)
    voted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Voter'
        verbose_name_plural = 'Voters'

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.user.email}"


class Vote(models.Model):
    """Individual votes cast by voters"""
    voter = models.ForeignKey(Voter, on_delete=models.CASCADE, related_name='votes')
    position = models.ForeignKey(Position, on_delete=models.CASCADE, related_name='votes')
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='votes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Vote'
        verbose_name_plural = 'Votes'
        unique_together = ['voter', 'position', 'candidate']

    def __str__(self):
        return f"{self.voter.user.username} voted for {self.candidate.fullname}"


class ElectionSettings(models.Model):
    """Global election settings"""
    election_title = models.CharField(max_length=200, default="Student Election 2024")
    election_active = models.BooleanField(default=True, help_text="Is voting currently open?")
    allow_revote = models.BooleanField(default=False, help_text="Can voters change their vote?")
    show_results_before_end = models.BooleanField(
        default=False, 
        help_text="Show live results to voters"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Election Settings'
        verbose_name_plural = 'Election Settings'

    def __str__(self):
        return self.election_title

    def save(self, *args, **kwargs):
        # Ensure only one settings instance exists
        if not self.pk and ElectionSettings.objects.exists():
            raise ValueError('Only one ElectionSettings instance is allowed')
        return super().save(*args, **kwargs)

    @classmethod
    def get_settings(cls):
        """Get or create the singleton settings instance"""
        settings, created = cls.objects.get_or_create(pk=1)
        return settings
