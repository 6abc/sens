from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import SensoryProfileSubmission, SensoryResponse


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class SensoryProfileForm(forms.ModelForm):
    class Meta:
        model = SensoryProfileSubmission
        fields = ['child_name', 'child_age']
        widgets = {
            'child_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter child name'}),
            'child_age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter age', 'min': 1, 'max': 18}),
        }


SENSORY_QUESTIONS = {
    'auditory': [
        'Responds negatively to unexpected or loud noises',
        'Holds hands over ears to protect against sound',
        'Has difficulty completing tasks when radio is on',
        'Is distracted or has trouble functioning if there is a lot of noise around',
        'Cannot work with background noise',
    ],
    'visual': [
        'Prefers to be in the dark',
        'Expresses discomfort during bright sunlight',
        'Squints or closes eyes to protect against light',
        'Happy to be in the dark',
        'Becomes frustrated when trying to find objects in competing backgrounds',
    ],
    'touch': [
        'Avoids getting messy in play',
        'Expresses distress during grooming',
        'Prefers long-sleeved clothing when it is warm',
        'Expresses discomfort at dental work or tooth brushing',
        'Avoids going barefoot especially in sand or grass',
    ],
    'movement': [
        'Becomes anxious or distressed when feet leave the ground',
        'Dislikes activities where head is upside down',
        'Avoids playground equipment or moving toys',
        'Dislikes riding in a car',
        'Holds head upright even when leaning to the side',
    ],
    'body_position': [
        'Seems to have weak muscles',
        'Tires easily especially when standing or holding particular position',
        'Has a weak grasp',
        'Cannot lift heavy objects',
        'Props to support self',
    ],
    'oral': [
        'Avoids certain tastes or food smells that are typically part of children diets',
        'Will only eat certain tastes',
        'Limits self to particular food textures or temperatures',
        'Picky eater especially regarding food textures',
        'Routinely smells non-food objects',
    ],
    'conduct': [
        'Has difficulty paying attention',
        'Looks away from tasks to notice all actions in the room',
        'Seems to have difficulty staying focused',
        'Leaves tasks unfinished',
        'Jumps from one activity to another so that it interferes with play',
    ],
}
