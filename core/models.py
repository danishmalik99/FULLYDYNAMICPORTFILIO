from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=120)
    title = models.CharField(max_length=160)
    short_bio = models.TextField()
    about_md = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    whatsapp_number = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    cv_file = models.FileField(upload_to='cv/', blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"


class Skill(models.Model):
    name = models.CharField(max_length=80)
    level = models.PositiveIntegerField(default=80)
    category = models.CharField(max_length=80, blank=True)

    def __str__(self):
        return f"{self.name} ({self.category})"

    class Meta:
        ordering = ['category', '-level']


class Education(models.Model):
    school = models.CharField(max_length=160)
    degree = models.CharField(max_length=160)
    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField(blank=True, null=True)
    details = models.TextField(blank=True)

    def __str__(self):
        return f"{self.degree} at {self.school}"

    class Meta:
        ordering = ['-start_year']
        verbose_name = "Education"
        verbose_name_plural = "Education"


class Experience(models.Model):
    role = models.CharField(max_length=160)
    company = models.CharField(max_length=160)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    summary = models.TextField()
    logo = models.ImageField(upload_to='experience/', blank=True, null=True)

    def __str__(self):
        return f"{self.role} at {self.company}"

    class Meta:
        ordering = ['-start_date']


class Achievement(models.Model):
    title = models.CharField(max_length=140)
    metric = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title}: {self.metric}"

    class Meta:
        ordering = ['id']


class Goal(models.Model):
    text = models.CharField(max_length=200)

    def __str__(self):
        return self.text

    class Meta:
        ordering = ['id']


class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    tech_tags = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    live_url = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.subject} from {self.name}"

    class Meta:
        ordering = ['-created_at']
