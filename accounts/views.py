from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render

from .forms import RegisterForm


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(request, "Account created successfully.")

            return redirect("reports:dashboard")

    else:

        form = RegisterForm()

    return render(request, "accounts/register.html", {
        "form": form
    })


def user_login(request):

    if request.user.is_authenticated:
        return redirect("reports:dashboard")

    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == "POST" and form.is_valid():

        login(request, form.get_user())

        messages.success(request, "Welcome back!")

        return redirect("reports:dashboard")

    return render(request, "accounts/login.html", {
        "form": form
    })


@login_required
def user_logout(request):

    logout(request)

    messages.success(request, "Logged out successfully.")

    return redirect("reports:home")
