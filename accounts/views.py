from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import RegisterForm

from evenement.models import Evenement


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect(
                "accounts:dashboard"
            )

        messages.error(
            request,
            "Nom d'utilisateur ou mot de passe incorrect."
        )

    return render(
        request,
        "accounts/login.html"
    )


def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            return redirect(
                "accounts:dashboard"
            )

    else:

        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form
        }
    )


def logout_view(request):

    logout(request)

    return redirect(
        "accounts:login"
    )


@login_required
def dashboard_view(request):

    nombre_evenements = Evenement.objects.count()

    evenements_recents = Evenement.objects.all()[:5]

    return render(
        request,
        "accounts/dashboard.html",
        {
            "nombre_evenements": nombre_evenements,
            "evenements_recents": evenements_recents,
        }
    )