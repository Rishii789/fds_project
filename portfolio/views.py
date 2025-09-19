from django.shortcuts import render, redirect, get_object_or_404
from .models import Project
from .forms import ContactForm, ProjectForm

def home(request):
    return render(request, 'portfolio/home.html')

def projects(request):
    projects = Project.objects.all()
    return render(request, 'portfolio/projects.html', {'projects': projects})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'portfolio/thankyou.html', {'name': form.cleaned_data['name']})
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})

def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('projects')
    else:
        form = ProjectForm()
    return render(request, 'portfolio/project_form.html', {'form': form, 'action': 'Create'})

def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('projects')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'portfolio/project_form.html', {'form': form, 'action': 'Update'})

def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('projects')
    return render(request, 'portfolio/project_confirm_delete.html', {'project': project})