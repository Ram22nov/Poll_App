from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from home.forms import VoteForm
from home.models import Poll, Vote


@login_required
def all_polls(request):
    return render(request, "all_polls.html", {"all_polls": Poll.objects.order_by("id")})


@login_required
def poll_detail(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    form = VoteForm(poll, request.POST or None)

    if form.is_valid():
        _, created = Vote.objects.get_or_create(
            poll=poll, user=request.user, defaults={"choice": form.cleaned_data["choice"]}
        )
        messages.info(request, "Vote saved." if created else "You have already voted.")
        return redirect("poll-detail", poll_id=poll.id)

    context = {
        "poll": poll,
        "form": form,
        "has_voted": poll.votes.filter(user=request.user).exists(),
        "results": poll.results(),
    }
    return render(request, "poll_detail.html", context)
