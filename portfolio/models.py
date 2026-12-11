from django.contrib.staticfiles import finders
from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse


def validate_static_path(value):
    """Reject image paths that don't exist, which would break the page."""
    if not finders.find(value):
        raise ValidationError(f'No static file found at "{value}".')


def split_lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


class Project(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=60)
    summary = models.CharField(max_length=250, blank=True, help_text='One sentence.')
    description = models.TextField(blank=True, help_text='Optional longer overview.')
    business_problem = models.TextField(blank=True)
    tools_used = models.CharField(max_length=300, blank=True, help_text='Separate with commas.')
    key_features = models.TextField(blank=True, help_text='One feature per line.')
    role = models.TextField('role / contribution', blank=True)
    challenges = models.TextField('biggest challenge', blank=True)
    lessons_learned = models.TextField('what I learned', blank=True)
    image = models.CharField(
        max_length=200, blank=True, validators=[validate_static_path],
        help_text='Path inside static/, e.g. portfolio/img/projects/chatbot.png',
    )
    image_alt = models.CharField('image description', max_length=200, blank=True)
    video = models.CharField(
        max_length=200, blank=True, validators=[validate_static_path],
        help_text='Path inside static/, e.g. portfolio/video/trailer.mp4',
    )
    video_cover = models.CharField(
        max_length=200, blank=True, validators=[validate_static_path],
        help_text='Still picture shown before the video plays.',
    )
    github_url = models.URLField('GitHub link', blank=True)
    demo_url = models.URLField('demo link', blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('portfolio:project_detail', args=[self.slug])

    @property
    def tools_list(self):
        return [tool.strip() for tool in self.tools_used.split(',') if tool.strip()]

    @property
    def features_list(self):
        return split_lines(self.key_features)


class Skill(models.Model):
    name = models.CharField(max_length=60, unique=True)
    category = models.CharField(max_length=60)
    description = models.CharField(max_length=200, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Experience(models.Model):
    class Kind(models.TextChoices):
        WORK = 'work', 'Work'
        EDUCATION = 'education', 'Education'

    kind = models.CharField(max_length=10, choices=Kind.choices)
    title = models.CharField('job title or degree', max_length=120)
    organization = models.CharField(max_length=120)
    dates = models.CharField(max_length=60, help_text='e.g. "Aug 2024 – Present"')
    details = models.TextField(blank=True, help_text='One bullet per line.')
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'experience'

    def __str__(self):
        return f'{self.title}, {self.organization}'

    @property
    def details_list(self):
        return split_lines(self.details)


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField(max_length=3000)
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-sent_at']

    def __str__(self):
        return f'{self.name} ({self.sent_at:%Y-%m-%d})'
