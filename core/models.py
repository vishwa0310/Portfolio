from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100, default='VISHWA M')
    role = models.CharField(max_length=150, default='Python Full Stack Developer')
    location = models.CharField(max_length=150, default='Coimbatore, Tamil Nadu')
    phone = models.CharField(max_length=30, default='+91 6379456078')
    email = models.EmailField(default='vishvam051@gmail.com')
    github = models.URLField(default='https://github.com/vishwa0310')
    focus = models.CharField(max_length=150, default='Django • FastAPI • React')
    summary = models.TextField()
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    resume = models.FileField(upload_to='resume/', blank=True, null=True)

    def __str__(self):
        return self.name


class SkillCategory(models.Model):
    category = models.CharField(max_length=100)
    items = models.TextField(help_text='Comma-separated skills. Example: Python, JavaScript')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name_plural = 'Skill Categories'

    def get_items_list(self):
        return [item.strip() for item in self.items.split(',') if item.strip()]

    def __str__(self):
        return self.category


class Project(models.Model):
    title = models.CharField(max_length=200)
    role = models.CharField(max_length=150, default='Python Full Stack Developer')
    tech = models.TextField(help_text='Comma-separated technologies. Example: Python, Django, React.js')
    highlights = models.TextField(help_text='Put each bullet point on a new line.')
    github = models.URLField(default='https://github.com/vishwa0310')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def get_tech_list(self):
        return [t.strip() for t in self.tech.split(',') if t.strip()]

    def get_highlights_list(self):
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]

    def __str__(self):
        return self.title


class Education(models.Model):
    degree = models.CharField(max_length=200)
    university = models.CharField(max_length=200)
    period = models.CharField(max_length=100)
    cgpa = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.degree} - {self.university}"


class Certification(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    period = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"