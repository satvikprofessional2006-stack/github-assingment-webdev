from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Repository


class WebsiteTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='avni',
            email='avni@example.com',
            password='pass12345',
            first_name='Avni',
        )
        Repository.objects.create(
            owner=self.user,
            name='django-todo-app',
            description='Simple todo list built with Django',
            language='Python',
            stars=10,
        )
        Repository.objects.create(
            owner=self.user,
            name='portfolio-page',
            description='Personal website using HTML and CSS',
            language='HTML',
            stars=4,
        )

    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_profile_page_loads(self):
        response = self.client.get(reverse('profile', args=['avni']))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'django-todo-app')

    def test_repository_list_and_filtering(self):
        response = self.client.get(reverse('repo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['repos']), 2)

        filtered = self.client.get(reverse('repo_list'), {'q': 'todo', 'language': 'Python'})
        self.assertEqual(filtered.status_code, 200)
        self.assertEqual(len(filtered.context['repos']), 1)

    def test_user_specific_repo_list(self):
        user2 = User.objects.create_user(username='satvik', password='pass12345')
        Repository.objects.create(owner=user2, name='satvik-repo', language='Python')

        response = self.client.get(reverse('user_repo_list', args=['satvik']))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['repos']), 1)
        self.assertEqual(response.context['total_count'], 1)
        self.assertEqual(response.context['owner'], user2)

    def test_signup_creates_user(self):
        response = self.client.post(reverse('signup'), {
            'first_name': 'Rahul Sharma',
            'username': 'rahul',
            'email': 'rahul@example.com',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='rahul').exists())

    def test_login_and_logout(self):
        login_response = self.client.post(reverse('login'), {
            'username': 'avni',
            'password': 'pass12345',
        })
        self.assertEqual(login_response.status_code, 302)

        logout_response = self.client.post(reverse('logout'))
        self.assertEqual(logout_response.status_code, 302)
