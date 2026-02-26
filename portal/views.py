from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, AssignmentForm     
from .models import StudentProfile, Assignment

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'portal/login.html', {'error': 'Invalid credentials'})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            StudentProfile.objects.create(
                user=user,
                age=form.cleaned_data['age'],
                profile_pic=form.cleaned_data['profile_pic']
            )

            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'portal/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        
    return render(request, 'portal/login.html')

from django.contrib.auth import logout

def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    assignments = Assignment.objects.filter(student=request.user)
    return render(request, 'portal/dashboard.html', {'assignments': assignments})

@login_required
def add_assignment(request):
    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.student = request.user
            assignment.save()
            return redirect('dashboard')
    else:
        form = AssignmentForm()
    return render(request, 'portal/add_assignment.html', {'form': form})

@login_required
def delete_assignment(request, id):
    assignment = Assignment.objects.get(id=id)
    assignment.delete()
    return redirect('dashboard')