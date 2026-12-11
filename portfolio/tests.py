from io import StringIO

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Project


class SiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('load_content', stdout=StringIO())

    def test_every_page_loads(self):
        for name in ['home', 'about', 'projects', 'skills', 'resume', 'contact']:
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(f'portfolio:{name}')).status_code, 200)

    def test_each_required_project_has_a_detail_page(self):
        required = {'chatbot', 'n8n-agent-workflow', 'langchain-agent',
                    'google-ai-studio-media', 'machine-learning', 'campus-skillswap'}
        self.assertLessEqual(required, set(Project.objects.values_list('slug', flat=True)))
        for project in Project.objects.all():
            with self.subTest(project=project.slug):
                response = self.client.get(project.get_absolute_url())
                for heading in ['Business problem', 'Tools used', 'Key features', 'My role',
                                'Biggest challenge', 'What I learned', 'Links']:
                    self.assertContains(response, heading)

    def test_unknown_project_is_404(self):
        self.assertEqual(self.client.get('/projects/nope/').status_code, 404)

    def test_loading_content_twice_does_not_duplicate(self):
        before = Project.objects.count()
        call_command('load_content', stdout=StringIO())
        self.assertEqual(Project.objects.count(), before)

    def test_contact_form_saves_message(self):
        response = self.client.post(reverse('portfolio:contact'), {
            'name': 'Ada', 'email': 'ada@example.com', 'message': 'Hello'}, follow=True)
        self.assertContains(response, 'your message was sent')
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_invalid_contact_form_shows_error(self):
        response = self.client.post(reverse('portfolio:contact'), {
            'name': 'Ada', 'email': 'nope', 'message': 'Hello'})
        self.assertContains(response, 'valid email')
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_inbox_requires_login(self):
        url = reverse('portfolio:inbox')
        self.assertRedirects(self.client.get(url), f'/login/?next={url}')
        self.client.force_login(User.objects.create_user('owner'))
        self.assertEqual(self.client.get(url).status_code, 200)
