from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from home.models import Poll, Vote


class PollTests(TestCase):
    fixtures = ["sample_polls"]

    def setUp(self):
        self.poll = Poll.objects.get(id=1)
        self.url = reverse("poll-detail", args=[self.poll.id])
        self.ada, self.bob = (User.objects.create_user(name) for name in ("ada", "bob"))

    def vote(self, user, choice):
        self.client.force_login(user)
        return self.client.post(self.url, {"choice": choice}, follow=True)

    def votes(self):
        return [result["votes"] for result in self.poll.results()]

    def test_polls_need_a_login(self):
        for url in (reverse("all-polls"), self.url):
            self.assertRedirects(self.client.get(url), f"{reverse('login-user')}?next={url}")

    def test_votes_are_counted_per_option(self):
        self.vote(self.ada, 1)
        page = self.vote(self.bob, 3)
        self.assertEqual(self.votes(), [1, 0, 1])
        self.assertContains(page, "1 vote (50%)", count=2)

    def test_second_vote_is_ignored(self):
        self.vote(self.ada, 1)
        self.assertContains(self.vote(self.ada, 2), "You have already voted.")
        self.assertEqual(self.votes(), [1, 0, 0])

    def test_the_database_refuses_a_second_vote(self):
        Vote.objects.create(poll=self.poll, user=self.ada, choice=1)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Vote.objects.create(poll=self.poll, user=self.ada, choice=2)

    def test_unknown_option_is_refused(self):
        self.vote(self.ada, 4)
        self.assertEqual(self.votes(), [0, 0, 0])

    def test_form_shows_the_option_texts(self):
        self.client.force_login(self.ada)
        self.assertContains(self.client.get(self.url), "Something else")
