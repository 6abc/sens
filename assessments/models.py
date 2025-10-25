from django.db import models
from django.contrib.auth.models import User


class SensoryProfileSubmission(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')
    child_name = models.CharField(max_length=200)
    child_age = models.IntegerField()
    submission_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-submission_date']
    
    def __str__(self):
        return f"{self.child_name} - {self.user.username} - {self.submission_date.strftime('%Y-%m-%d')}"


class SensoryResponse(models.Model):
    FREQUENCY_CHOICES = [
        (1, 'Almost Never'),
        (2, 'Occasionally'),
        (3, 'Frequently'),
        (4, 'Almost Always'),
    ]
    
    CATEGORY_CHOICES = [
        ('auditory', 'Auditory Processing'),
        ('visual', 'Visual Processing'),
        ('touch', 'Touch/Tactile Processing'),
        ('movement', 'Movement/Vestibular Processing'),
        ('body_position', 'Body Position/Proprioception'),
        ('oral', 'Oral Sensory Processing'),
        ('conduct', 'Conduct/Behavioral Responses'),
    ]
    
    submission = models.ForeignKey(SensoryProfileSubmission, on_delete=models.CASCADE, related_name='responses')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    question_number = models.IntegerField()
    question_text = models.TextField()
    response = models.IntegerField(choices=FREQUENCY_CHOICES)
    
    class Meta:
        ordering = ['category', 'question_number']
    
    def __str__(self):
        return f"{self.submission.child_name} - {self.category} - Q{self.question_number}"
