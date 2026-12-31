from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="all-polls")),
    path("admin/", admin.site.urls),
    path("auth/", include("accounts.urls")),
    path("polls/", include("home.urls")),
]
