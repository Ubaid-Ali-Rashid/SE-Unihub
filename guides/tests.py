from django.test import TestCase
from django.utils import timezone

from campus.models import Department
from community.models import Answer, Event, Question, Society
from accounts.models import User

from .models import FAQ, Category, Course, Deadline, Guideline


class ModelSmokeTests(TestCase):
    """Creates one row of every new table so a broken relation shows up early."""

    def test_guides_models(self):
        dept = Department.objects.create(name="Physics", code="PHY")
        cat = Category.objects.create(name="Fees", kind="deadline")
        Guideline.objects.create(category=cat, title="Dress code", body="Be neat.")
        Course.objects.create(department=dept, code="PHY-101", title="Mechanics", semester=1)
        d = Deadline.objects.create(category=cat, title="Fee", due_date=timezone.now())
        FAQ.objects.create(category=cat, question="Q?", answer="A.")
        self.assertIsNone(d.department)          # university-wide deadline
        self.assertEqual(str(cat), "Fees (deadline)")

    def test_community_models(self):
        u = User.objects.create_user("u", "u@x.com", "pw12345678!")
        soc = Society.objects.create(name="Debate Club")
        ev = Event.objects.create(society=soc, title="Open mic", starts_at=timezone.now())
        q = Question.objects.create(user=u, title="Where is the library?")
        a = Answer.objects.create(question=q, user=u, body="Block B")
        self.assertFalse(a.is_approved)          # needs staff approval
        self.assertIsNone(ev.location)
