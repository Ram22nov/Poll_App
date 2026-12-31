from django.contrib import admin

from home.models import Poll, Vote


@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ("statement", "option1", "option2", "option3")


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ("poll", "user", "choice")
    list_filter = ("poll",)
