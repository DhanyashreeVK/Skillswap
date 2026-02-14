from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Skill
from .forms import SkillForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# -------------------------------
# Home Page - List all skills
# -------------------------------
def home(request):
    skills = Skill.objects.all().order_by('-created_at')
    return render(request, 'skills/home.html', {'skills': skills})


# -------------------------------
# Signup Page
# -------------------------------
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'skills/signup.html', {'form': form})


# -------------------------------
# Create Skill
# -------------------------------
@login_required
def skill_create(request):
    if request.method == "POST":
        form = SkillForm(request.POST, request.FILES)  # ✅ Include request.FILES
        if form.is_valid():
            skill = form.save(commit=False)
            skill.creator = request.user  # Assign logged-in user
            skill.save()
            return redirect('home')
    else:
        form = SkillForm()
    return render(request, 'skills/skill_form.html', {'form': form})


# -------------------------------
# Update Skill
# -------------------------------
@login_required
def skill_update(request, pk):
    skill = get_object_or_404(Skill, pk=pk)

    # Only creator can edit
    if skill.creator != request.user:
        return redirect('home')

    if request.method == "POST":
        form = SkillForm(request.POST, request.FILES, instance=skill)  # ✅ Include request.FILES
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = SkillForm(instance=skill)

    return render(request, 'skills/skill_form.html', {'form': form})


# -------------------------------
# Delete Skill
# -------------------------------
@login_required
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk)

    # Only creator can delete
    if skill.creator != request.user:
        return redirect('home')

    if request.method == "POST":
        skill.delete()
        return redirect('home')

    return render(request, 'skills/skill_confirm_delete.html', {'skill': skill})


# -------------------------------
# Skill Detail Page
# -------------------------------
def skill_detail(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    return render(request, 'skills/skill_detail.html', {'skill': skill})
