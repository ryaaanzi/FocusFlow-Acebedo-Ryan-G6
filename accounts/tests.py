
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone

from .models import Profile, ActivityRecord
from .forms import RegistrationForm, ActivityRecordForm


class AccountFeatureTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student1',
            email='student@example.com',
            password='StrongPass123!'
        )
        self.student_profile = Profile.objects.create(
            user=self.student,
            role='STUDENT'
        )

        self.other_user = User.objects.create_user(
            username='student2',
            email='student2@example.com',
            password='StrongPass123!'
        )
        Profile.objects.create(
            user=self.other_user,
            role='STUDENT'
        )

    def test_valid_registration(self):
        response = self.client.post(
            reverse('register'),
            {
                'first_name': 'Test',
                'last_name': 'User',
                'username': 'newstudent',
                'email': 'newstudent@example.com',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            }
        )

        self.assertRedirects(response, reverse('login'))
        self.assertTrue(
            User.objects.filter(username='newstudent').exists()
        )
        self.assertTrue(
            Profile.objects.filter(
                user__username='newstudent',
                role='STUDENT'
            ).exists()
        )

    def test_invalid_registration(self):
        form = RegistrationForm(data={
            'first_name': '',
            'last_name': 'User',
            'username': 'invalidstudent',
            'email': 'invalid@example.com',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })

        self.assertFalse(form.is_valid())

    def test_duplicate_email_registration_is_rejected(self):
        form = RegistrationForm(data={
            'first_name': 'Another',
            'last_name': 'User',
            'username': 'anotherstudent',
            'email': 'STUDENT@example.com',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_valid_login(self):
        response = self.client.post(
            reverse('login'),
            {
                'username': 'student1',
                'password': 'StrongPass123!'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse('dashboard'))

    def test_invalid_login(self):
        response = self.client.post(
            reverse('login'),
            {
                'username': 'student1',
                'password': 'WrongPassword123!'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_activity_list_requires_login(self):
        response = self.client.get(reverse('activity_list'))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_student_can_access_student_dashboard(self):
        self.client.force_login(self.student)

        response = self.client.get(
            reverse('student_dashboard')
        )

        self.assertEqual(response.status_code, 200)

    def test_student_cannot_access_admin_dashboard(self):
        self.client.force_login(self.student)

        response = self.client.get(
            reverse('admin_dashboard')
        )

        self.assertEqual(response.status_code, 403)

    def test_activity_form_rejects_invalid_duration(self):
        form = ActivityRecordForm(data={
            'activity_name': 'Studying',
            'activity_type': 'PRODUCTIVE',
            'duration_minutes': 0,
            'recorded_at': '2026-12-07T10:00',
            'notes': '',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('duration_minutes', form.errors)

    def test_student_cannot_access_another_users_activity(self):
        activity = ActivityRecord.objects.create(
            user=self.other_user,
            activity_name='Other User Activity',
            activity_type='PRODUCTIVE',
            duration_minutes=30,
            recorded_at=timezone.now()
        )

        self.client.force_login(self.student)

        response = self.client.get(
            reverse('activity_update', kwargs={'pk': activity.pk})
        )
        self.assertEqual(response.status_code, 404)

        response = self.client.post(
            reverse('activity_delete', kwargs={'pk': activity.pk})
        )
        self.assertEqual(response.status_code, 404)

        self.assertTrue(
            ActivityRecord.objects.filter(pk=activity.pk).exists()
        )

    def test_activity_delete_get_does_not_delete_record(self):
        activity = ActivityRecord.objects.create(
            user=self.student,
            activity_name='Test Activity',
            activity_type='PRODUCTIVE',
            duration_minutes=30,
            recorded_at=timezone.now()
        )

        self.client.force_login(self.student)

        response = self.client.get(
            reverse('activity_delete', kwargs={'pk': activity.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            ActivityRecord.objects.filter(pk=activity.pk).exists()
        )
