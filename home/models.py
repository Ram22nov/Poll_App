from django.conf import settings
from django.db import models


class Poll(models.Model):
    statement = models.CharField(max_length=255)
    option1 = models.CharField(max_length=55)
    option2 = models.CharField(max_length=55)
    option3 = models.CharField(max_length=55)

    def __str__(self):
        return self.statement

    @property
    def options(self):
        return [(1, self.option1), (2, self.option2), (3, self.option3)]

    def results(self):
        """One row per option: its text, its votes and its share of all votes in percent."""
        counts = dict(self.votes.values_list("choice").annotate(models.Count("id")))
        total = sum(counts.values())
        return [
            {
                "text": text,
                "votes": counts.get(number, 0),
                "percent": round(100 * counts.get(number, 0) / total) if total else 0,
            }
            for number, text in self.options
        ]


class Vote(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name="votes")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    choice = models.PositiveSmallIntegerField(choices=[(1, 1), (2, 2), (3, 3)])

    class Meta:
        # The database refuses a second vote, even if two requests arrive at the same moment.
        constraints = [
            models.UniqueConstraint(fields=["poll", "user"], name="one_vote_per_user_and_poll")
        ]

    def __str__(self):
        return f"{self.user} on {self.poll}: option {self.choice}"
