from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

PASSWORD = "correct horse battery"


class AccountTests(TestCase):
    fixtures = ["sample_polls"]

    def register(self, username="ada", password=PASSWORD):
        return self.client.post(
            reverse("register-user"), {"username": username, "password": password}, follow=True
        )

    def login(self, password=PASSWORD, **extra):
        return self.client.post(
            reverse("login-user"), {"username": "ada", "password": password, **extra}
        )

    def test_register_then_log_in_and_out(self):
        self.assertContains(self.register(), "Account created")
        self.assertRedirects(self.login(), reverse("all-polls"))
        self.client.get(reverse("logout-user"))
        self.assertEqual(self.client.get(reverse("all-polls")).status_code, 302)

    def test_username_can_only_be_used_once(self):
        self.register()
        self.assertContains(self.register(), "already taken")
        self.assertEqual(User.objects.count(), 1)

    def test_weak_password_is_refused(self):
        self.assertContains(self.register(password="12345"), "too short")
        self.assertEqual(User.objects.count(), 0)

    def test_wrong_password(self):
        self.register()
        self.assertContains(self.login(password="wrong"), "Wrong username or password")

    def test_login_only_redirects_within_the_site(self):
        self.register()
        self.assertRedirects(
            self.login(next=reverse("poll-detail", args=[1])), reverse("poll-detail", args=[1])
        )
        self.assertRedirects(self.login(next="https://example.com/"), reverse("all-polls"))
