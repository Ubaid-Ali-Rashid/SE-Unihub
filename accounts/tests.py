from django.core import mail
from django.test import TestCase
from django.urls import reverse

from campus.models import Department

from .models import User

GOOD_PW = "Fresher#2026x"


class AuthTests(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(name="Computer Science", code="CS")
        self.user = User.objects.create_user(
            "ali", "ali@uni.edu", GOOD_PW, first_name="Ali"
        )

    def signup_data(self, **over):
        data = {
            "username": "sara", "first_name": "Sara", "last_name": "Khan",
            "email": "sara@uni.edu", "department": self.dept.pk, "batch_year": 2026,
            "password1": GOOD_PW, "password2": GOOD_PW,
        }
        data.update(over)
        return data

    def test_pages_load(self):
        for name in ["signup", "login", "password_reset", "password_reset_done", "password_reset_complete"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)

    def test_signup_creates_student_and_logs_in(self):
        r = self.client.post(reverse("signup"), self.signup_data())
        self.assertRedirects(r, reverse("home"))
        u = User.objects.get(username="sara")
        self.assertEqual(u.role, "student")
        self.assertEqual(u.department, self.dept)
        self.assertEqual(self.client.get(reverse("home")).context["user"], u)

    def test_signup_cannot_choose_role(self):
        self.client.post(reverse("signup"), self.signup_data(role="admin", is_staff="on"))
        u = User.objects.get(username="sara")
        self.assertEqual(u.role, "student")
        self.assertFalse(u.is_staff)

    def test_signup_rejects_duplicate_email(self):
        r = self.client.post(reverse("signup"), self.signup_data(email="ALI@uni.edu"))
        self.assertEqual(r.status_code, 200)
        self.assertFalse(User.objects.filter(username="sara").exists())

    def test_signup_rejects_weak_password(self):
        r = self.client.post(reverse("signup"), self.signup_data(password1="12345678", password2="12345678"))
        self.assertEqual(r.status_code, 200)
        self.assertFalse(User.objects.filter(username="sara").exists())

    def test_login_with_username_and_with_email(self):
        for ident in ("ali", "ali@uni.edu", "ALI@UNI.EDU"):
            self.client.logout()
            r = self.client.post(reverse("login"), {"username": ident, "password": GOOD_PW})
            self.assertRedirects(r, reverse("home"), msg_prefix=ident)

    def test_login_wrong_password(self):
        r = self.client.post(reverse("login"), {"username": "ali", "password": "nope"})
        self.assertEqual(r.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_requires_post(self):
        self.client.login(username="ali", password=GOOD_PW)
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)
        self.client.post(reverse("logout"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_password_reset_full_flow(self):
        r = self.client.post(reverse("password_reset"), {"email": "ali@uni.edu"})
        self.assertRedirects(r, reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        link = [l for l in mail.outbox[0].body.splitlines() if "/accounts/reset/" in l][0].strip()
        path = link.split("testserver")[1]
        r = self.client.get(path, follow=True)  # Django swaps the token into the session
        self.assertEqual(r.status_code, 200)
        r = self.client.post(r.request["PATH_INFO"], {"new_password1": "Brand#New2026", "new_password2": "Brand#New2026"})
        self.assertRedirects(r, reverse("password_reset_complete"))
        self.assertTrue(User.objects.get(username="ali").check_password("Brand#New2026"))

    def test_password_reset_unknown_email_gives_same_answer(self):
        r = self.client.post(reverse("password_reset"), {"email": "ghost@uni.edu"})
        self.assertRedirects(r, reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox), 0)

    def test_password_change_needs_login(self):
        r = self.client.get(reverse("password_change"))
        self.assertEqual(r.status_code, 302)
        self.assertIn(reverse("login"), r.url)
