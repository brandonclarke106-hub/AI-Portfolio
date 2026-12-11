from django.core.management.base import BaseCommand
from django.db import transaction

from portfolio.content import EXPERIENCE, PROJECTS, SKILLS
from portfolio.models import Experience, Project, Skill


class Command(BaseCommand):
    help = 'Replace projects, skills and experience with what is in portfolio/content.py'

    @transaction.atomic
    def handle(self, *args, **options):
        for model, entries in [(Project, PROJECTS), (Skill, SKILLS), (Experience, EXPERIENCE)]:
            model.objects.all().delete()
            for order, fields in enumerate(entries, start=1):
                obj = model(order=order, **fields)
                obj.full_clean()
                obj.save()
            self.stdout.write(f'{model._meta.verbose_name_plural}: {len(entries)} loaded')
