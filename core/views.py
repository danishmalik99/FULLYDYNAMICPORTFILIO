from django.shortcuts import render
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.core.mail import send_mail
from django.conf import settings
from .models import (
    Profile, Skill, Education, Experience,
    Achievement, Goal, Project, ContactMessage
)


@ensure_csrf_cookie
def home_view(request):
    profile = Profile.objects.first()
    
    skills = Skill.objects.all()
    skills_by_category = {}
    for skill in skills:
        category = skill.category or 'Other'
        if category not in skills_by_category:
            skills_by_category[category] = []
        skills_by_category[category].append(skill)
    
    education = Education.objects.all()
    experiences = Experience.objects.all()
    goals = Goal.objects.all()
    achievements = Achievement.objects.all()
    
    context = {
        'profile': profile,
        'skills_by_category': skills_by_category,
        'education': education,
        'experiences': experiences,
        'goals': goals,
        'achievements': achievements,
    }
    return render(request, 'core/home.html', context)


def projects_view(request):
    projects = Project.objects.all()
    paginator = Paginator(projects, 12)
    
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'projects': page_obj.object_list,
        'profile': Profile.objects.first(),
    }
    return render(request, 'core/projects.html', context)


def projects_api(request):
    page_number = request.GET.get('page', 1)
    projects = Project.objects.all()
    paginator = Paginator(projects, 12)
    
    try:
        page_obj = paginator.get_page(page_number)
    except Exception as e:
        return JsonResponse({'ok': False, 'error': str(e)})
    
    projects_data = []
    for project in page_obj.object_list:
        projects_data.append({
            'title': project.title,
            'slug': project.slug,
            'description': project.description,
            'tech_tags': project.tech_tags,
            'image_url': project.image.url if project.image else None,
            'github_url': project.github_url,
            'live_url': project.live_url,
            'is_featured': project.is_featured,
        })
    
    return JsonResponse({
        'ok': True,
        'projects': projects_data,
        'has_next': page_obj.has_next(),
        'has_previous': page_obj.has_previous(),
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
    })


@require_POST
def contact_api(request):
    try:
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        
        if not all([name, email, subject, message]):
            return JsonResponse({
                'ok': False,
                'error': 'All fields are required.'
            })
        
        contact_message = ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        
        email_subject = f'Portfolio Contact: {subject}'
        email_body = f'''
New contact message received:

From: {name} ({email})
Subject: {subject}

Message:
{message}
        '''
        
        try:
            send_mail(
                email_subject,
                email_body,
                settings.DEFAULT_FROM_EMAIL,
                [settings.CONTACT_RECIPIENT_EMAIL],
                fail_silently=False,
            )
        except Exception as e:
            print(f"Email sending failed: {e}")
        
        return JsonResponse({
            'ok': True,
            'message': 'Your message has been sent successfully!'
        })
        
    except Exception as e:
        return JsonResponse({
            'ok': False,
            'error': str(e)
        })
