from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm, SensoryProfileForm, SENSORY_QUESTIONS
from .models import SensoryProfileSubmission, SensoryResponse


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = RegistrationForm()
    return render(request, 'assessments/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'assessments/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully')
    return redirect('login')


@login_required
def dashboard(request):
    submissions = SensoryProfileSubmission.objects.filter(user=request.user)
    return render(request, 'assessments/dashboard.html', {'submissions': submissions})


@login_required
def new_submission(request):
    if request.method == 'POST':
        form = SensoryProfileForm(request.POST)
        if form.is_valid():
            missing_responses = []
            for category, questions in SENSORY_QUESTIONS.items():
                for idx in range(1, len(questions) + 1):
                    response_value = request.POST.get(f'{category}_{idx}')
                    if not response_value:
                        missing_responses.append(f'{category} question {idx}')
            
            if missing_responses:
                messages.error(request, f'Please answer all questions. Missing: {", ".join(missing_responses)}')
                return render(request, 'assessments/new_submission.html', {
                    'form': form,
                    'questions': SENSORY_QUESTIONS,
                    'frequency_choices': [
                        (1, 'Almost Never'),
                        (2, 'Occasionally'),
                        (3, 'Frequently'),
                        (4, 'Almost Always'),
                    ]
                })
            
            submission = form.save(commit=False)
            submission.user = request.user
            submission.save()
            
            for category, questions in SENSORY_QUESTIONS.items():
                for idx, question_text in enumerate(questions, 1):
                    response_value = request.POST.get(f'{category}_{idx}')
                    SensoryResponse.objects.create(
                        submission=submission,
                        category=category,
                        question_number=idx,
                        question_text=question_text,
                        response=int(response_value)
                    )
            
            messages.success(request, 'Sensory profile submitted successfully!')
            return redirect('dashboard')
    else:
        form = SensoryProfileForm()
    
    frequency_choices = [
        (1, 'Almost Never'),
        (2, 'Occasionally'),
        (3, 'Frequently'),
        (4, 'Almost Always'),
    ]
    
    return render(request, 'assessments/new_submission.html', {
        'form': form,
        'questions': SENSORY_QUESTIONS,
        'frequency_choices': frequency_choices
    })


# @login_required
# def view_submission(request, submission_id):
#     submission = get_object_or_404(SensoryProfileSubmission, id=submission_id, user=request.user)
#     responses = submission.responses.all()
    
#     responses_by_category = {}
#     for response in responses:
#         if response.category not in responses_by_category:
#             responses_by_category[response.category] = []
#         responses_by_category[response.category].append(response)
    
#     return render(request, 'assessments/view_submission.html', {
#         'submission': submission,
#         'responses_by_category': responses_by_category
#     })

@login_required
def view_submission(request, submission_id):
    # Allow superusers to see all submissions
    if request.user.is_superuser:
        submission = get_object_or_404(SensoryProfileSubmission, id=submission_id)
    else:
        submission = get_object_or_404(SensoryProfileSubmission, id=submission_id, user=request.user)

    responses = submission.responses.all()

    # Group responses by category
    responses_by_category = {}
    for response in responses:
        responses_by_category.setdefault(response.category, []).append(response)

    return render(request, 'assessments/view_submission.html', {
        'submission': submission,
        'responses_by_category': responses_by_category
    })

@login_required
def submission_list(request):
    if request.user.is_superuser:
        submissions = SensoryProfileSubmission.objects.all()
    else:
        submissions = SensoryProfileSubmission.objects.filter(user=request.user)
    return render(request, 'assessments/submission_list.html', {'submissions': submissions})