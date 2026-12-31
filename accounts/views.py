from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme


def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if User.objects.filter(username=username).exists():
            messages.info(request, "That username is already taken.")
            return redirect("register-user")

        user = User(username=username)
        try:
            user.full_clean(exclude=["password"])
            validate_password(password, user)
        except ValidationError as error:
            for message in error.messages:
                messages.info(request, message)
            return redirect("register-user")

        user.set_password(password)
        user.save()
        messages.info(request, "Account created. Please log in.")
        return redirect("login-user")

    return render(request, "register.html")


def login_user(request):
    next_page = request.POST.get("next") or request.GET.get("next") or ""
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username", ""),
            password=request.POST.get("password", ""),
        )
        if user is None:
            messages.info(request, "Wrong username or password.")
        else:
            login(request, user)
            # Only follow links back into this site.
            if url_has_allowed_host_and_scheme(next_page, {request.get_host()}):
                return redirect(next_page)
            return redirect("all-polls")

    return render(request, "login.html", {"next": next_page})


def logout_user(request):
    logout(request)
    messages.info(request, "You are logged out.")
    return redirect("login-user")
