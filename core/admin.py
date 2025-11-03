from django.contrib import admin
from .models import (
    Profile, Skill, Education, Experience,
    Achievement, Goal, Project, ContactMessage
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'github_url', 'linkedin_url', 'facebook_url']
    search_fields = ['name', 'title', 'email']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'title', 'short_bio', 'about_md', 'profile_image', 'cv_file')
        }),
        ('Social Media Links', {
            'fields': ('email', 'github_url', 'linkedin_url', 'facebook_url', 'whatsapp_number')
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'level']
    list_filter = ['category']
    search_fields = ['name', 'category']
    ordering = ['category', '-level']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'school', 'start_year', 'end_year']
    list_filter = ['start_year']
    search_fields = ['school', 'degree']
    ordering = ['-start_year']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['role', 'company', 'start_date', 'end_date']
    list_filter = ['start_date', 'company']
    search_fields = ['role', 'company']
    ordering = ['-start_date']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['title', 'metric']
    search_fields = ['title', 'metric']


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ['text']
    search_fields = ['text']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'is_featured', 'created_at']
    list_filter = ['is_featured', 'created_at']
    search_fields = ['title', 'description', 'tech_tags']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-created_at']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['subject', 'name', 'email', 'created_at', 'handled']
    list_filter = ['handled', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
