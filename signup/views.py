from django.shortcuts import render, redirect
from .forms import SignupForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import CustomUser
# Create your views here.

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('login')
    else:
        form = SignupForm()
    
    return render(request, 'signup/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')


            user = authenticate(
                username= username,
                password = password
            )

            if user is not None:
                login(request, user)

            if user.role == 'student':
                return redirect('student_dashboard')
            elif user.role == 'teacher':
                return redirect('teacher_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'signup/login.html', {'form': form})

@login_required
def student_dashboard(request):
    if request.user.role != 'student':
        return redirect('login')
    return render(request, 'signup/student_dashboard.html')


@login_required
def teacher_dashboard(request):
    if request.user.role != 'teacher':
        return redirect('login')
    return render(request, 'signup/teacher_dashboard.html')

@login_required
def all_students(request):
    students = CustomUser.objects.filter(role='student')

    context = {
        'students': students
    }

    return render(request, 'signup/all_students.html', context)