from django.contrib.auth.models import User
from django.db import models

LANGUAGES = [
    ('Python', 'Python'),
    ('JavaScript', 'JavaScript'),
    ('HTML', 'HTML'),
    ('CSS', 'CSS'),
    ('Java', 'Java'),
    ('Go', 'Go'),
]


class Repository(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=250, blank=True)
    language = models.CharField(max_length=20, choices=LANGUAGES, default='Python')
    stars = models.IntegerField(default=0)
    forks = models.IntegerField(default=0)
    readme = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.owner.username + '/' + self.name
