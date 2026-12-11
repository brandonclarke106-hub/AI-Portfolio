from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import ContactMessage, Experience, Project, Skill


def home(request):
    return render(request, 'portfolio/home.html', {'projects': Project.objects.all()})


def about(request):
    return render(request, 'portfolio/about.html')


def project_list(request):
    return render(request, 'portfolio/project_list.html', {'projects': Project.objects.all()})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    projects = list(Project.objects.all())
    index = projects.index(project)
    return render(request, 'portfolio/project_detail.html', {
        'project': project,
        'previous': projects[index - 1] if index > 0 else None,
        'next': projects[index + 1] if index + 1 < len(projects) else None,
    })


def skills_by_category():
    groups = {}
    for skill in Skill.objects.all():
        groups.setdefault(skill.category, []).append(skill)
    return groups


def skills(request):
    return render(request, 'portfolio/skills.html', {'skill_groups': skills_by_category()})


def resume(request):
    return render(request, 'portfolio/resume.html', {
        'work': Experience.objects.filter(kind=Experience.Kind.WORK),
        'education': Experience.objects.filter(kind=Experience.Kind.EDUCATION),
        'skill_groups': skills_by_category(),
        'projects': Project.objects.all(),
    })


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Thanks, your message was sent.')
        return redirect('portfolio:contact')
    return render(request, 'portfolio/contact.html', {'form': form})


@login_required
def inbox(request):
    return render(request, 'portfolio/inbox.html', {'inbox': ContactMessage.objects.all()})
