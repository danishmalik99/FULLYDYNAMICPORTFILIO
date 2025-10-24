#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_site.settings')
django.setup()

from core.models import Profile, Skill, Education, Experience, Achievement, Goal, Project
from datetime import date

Profile.objects.all().delete()
Skill.objects.all().delete()
Education.objects.all().delete()
Experience.objects.all().delete()
Achievement.objects.all().delete()
Goal.objects.all().delete()
Project.objects.all().delete()

profile = Profile.objects.create(
    name="YOUR_NAME",
    title="YOUR_TITLE",
    short_bio="YOUR_SHORT_BIO - A passionate developer crafting beautiful and functional web applications.",
    about_md="ABOUT_MD\n\nI am a dedicated software engineer with expertise in full-stack development. My journey in tech has been driven by curiosity and a passion for solving complex problems.\n\nWith years of experience in modern web technologies, I specialize in building scalable applications that deliver exceptional user experiences.",
    github_url="https://github.com/YOUR_USERNAME",
    linkedin_url="https://linkedin.com/in/YOUR_USERNAME",
    email="YOUR_EMAIL@example.com"
)

skills_data = [
    ("Python", 95, "Backend"),
    ("Django", 90, "Backend"),
    ("JavaScript", 88, "Frontend"),
    ("React", 85, "Frontend"),
    ("HTML/CSS", 92, "Frontend"),
    ("PostgreSQL", 87, "Database"),
    ("Git", 90, "Tools"),
    ("Docker", 80, "Tools"),
]

for name, level, category in skills_data:
    Skill.objects.create(name=name, level=level, category=category)

education_data = [
    {
        "school": "University Name",
        "degree": "Bachelor of Science in Computer Science",
        "start_year": 2018,
        "end_year": 2022,
        "details": "Focus on software engineering, algorithms, and data structures."
    },
    {
        "school": "Tech Bootcamp",
        "degree": "Full Stack Web Development Certification",
        "start_year": 2022,
        "end_year": 2023,
        "details": "Intensive training in modern web technologies and frameworks."
    }
]

for edu in education_data:
    Education.objects.create(**edu)

experience_data = [
    {
        "role": "Senior Software Engineer",
        "company": "Tech Company Inc.",
        "start_date": date(2023, 1, 1),
        "end_date": None,
        "summary": "• Led development of microservices architecture\n• Improved application performance by 40%\n• Mentored junior developers"
    },
    {
        "role": "Full Stack Developer",
        "company": "Startup XYZ",
        "start_date": date(2021, 6, 1),
        "end_date": date(2022, 12, 31),
        "summary": "• Built responsive web applications\n• Implemented RESTful APIs\n• Collaborated with cross-functional teams"
    },
    {
        "role": "Junior Developer",
        "company": "Digital Agency",
        "start_date": date(2020, 1, 1),
        "end_date": date(2021, 5, 31),
        "summary": "• Developed client websites\n• Fixed bugs and improved code quality\n• Learned best practices in agile development"
    }
]

for exp in experience_data:
    Experience.objects.create(**exp)

achievements = [
    {"title": "Projects Completed", "metric": "15+", "description": "Successfully delivered projects"},
    {"title": "Years Experience", "metric": "5+", "description": "In software development"},
    {"title": "Client Satisfaction", "metric": "98%", "description": "Positive feedback rate"},
    {"title": "Code Contributions", "metric": "1000+", "description": "GitHub commits"}
]

for ach in achievements:
    Achievement.objects.create(**ach)

goals = [
    "Master cloud architecture and deployment strategies",
    "Contribute to more open-source projects",
    "Build innovative solutions that make a difference",
    "Continuously learn emerging technologies",
    "Mentor aspiring developers in the tech community"
]

for goal_text in goals:
    Goal.objects.create(text=goal_text)

projects_data = [
    {
        "title": "E-Commerce Platform",
        "slug": "ecommerce-platform",
        "description": "A full-featured e-commerce platform with payment integration, inventory management, and admin dashboard. Built with Django and React.",
        "tech_tags": "Django,React,PostgreSQL,Stripe,Redis",
        "github_url": "https://github.com/YOUR_USERNAME/ecommerce",
        "live_url": "https://demo-ecommerce.example.com",
        "is_featured": True
    },
    {
        "title": "Task Management App",
        "slug": "task-management",
        "description": "A collaborative task management application with real-time updates, team collaboration features, and analytics dashboard.",
        "tech_tags": "React,Node.js,MongoDB,Socket.io",
        "github_url": "https://github.com/YOUR_USERNAME/task-manager",
        "live_url": "https://demo-tasks.example.com",
        "is_featured": True
    },
    {
        "title": "Portfolio Website",
        "slug": "portfolio-website",
        "description": "A modern, responsive portfolio website showcasing projects and skills. Built with Django templates and Tailwind CSS.",
        "tech_tags": "Django,Tailwind CSS,JavaScript,Bootstrap",
        "github_url": "https://github.com/YOUR_USERNAME/portfolio",
        "live_url": "https://yourportfolio.example.com",
        "is_featured": False
    },
    {
        "title": "Weather Dashboard",
        "slug": "weather-dashboard",
        "description": "Real-time weather monitoring dashboard with forecast data, interactive maps, and historical trends visualization.",
        "tech_tags": "Python,Flask,Chart.js,OpenWeather API",
        "github_url": "https://github.com/YOUR_USERNAME/weather-app",
        "live_url": "https://demo-weather.example.com",
        "is_featured": False
    },
    {
        "title": "Blog Platform",
        "slug": "blog-platform",
        "description": "A content management system for bloggers with markdown support, SEO optimization, and comment moderation.",
        "tech_tags": "Django,PostgreSQL,Markdown,TinyMCE",
        "github_url": "https://github.com/YOUR_USERNAME/blog-cms",
        "live_url": "https://demo-blog.example.com",
        "is_featured": False
    },
    {
        "title": "Inventory Tracker",
        "slug": "inventory-tracker",
        "description": "Enterprise inventory management system with barcode scanning, stock alerts, and comprehensive reporting.",
        "tech_tags": "Django,React,PostgreSQL,REST API",
        "github_url": "https://github.com/YOUR_USERNAME/inventory",
        "live_url": None,
        "is_featured": False
    }
]

for proj in projects_data:
    Project.objects.create(**proj)

print("Demo data created successfully!")
print(f"Created:")
print(f"  - 1 Profile")
print(f"  - {Skill.objects.count()} Skills")
print(f"  - {Education.objects.count()} Education records")
print(f"  - {Experience.objects.count()} Experience records")
print(f"  - {Achievement.objects.count()} Achievements")
print(f"  - {Goal.objects.count()} Goals")
print(f"  - {Project.objects.count()} Projects")
print(f"\nAdmin credentials:")
print(f"  Username: admin")
print(f"  Password: admin123")
print(f"  Admin URL: http://localhost:5000/admin/")
