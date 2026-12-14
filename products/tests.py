from django.test import TestCase
from django.contrib.auth.models import Permission, User
from django.urls import reverse


class PermissionsPageTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username='permissions-admin',
            email='admin@example.com',
            password='test-password',
        )
        self.target_user = User.objects.create_user(
            username='permissions-target',
            password='test-password',
        )
        self.permission = Permission.objects.get(
            content_type__app_label='main',
            codename='view_avanceclient',
        )
        self.url = reverse('products:permissionspage')

    def test_non_superusers_cannot_manage_permissions(self):
        self.client.force_login(self.target_user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 403)

    def test_superuser_can_replace_a_users_direct_permissions(self):
        self.client.force_login(self.admin)

        response = self.client.post(self.url, {
            'user_id': self.target_user.pk,
            'permissions': [self.permission.pk],
        })

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            User.objects.get(pk=self.target_user.pk).has_perm('main.view_avanceclient')
        )

        response = self.client.post(self.url, {'user_id': self.target_user.pk})

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            User.objects.get(pk=self.target_user.pk).has_perm('main.view_avanceclient')
        )
