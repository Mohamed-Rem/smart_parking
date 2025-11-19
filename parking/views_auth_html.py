# C’est pour l’authentification côté interface web (les pages HTML)
# Ce fichier gère la navigation et les formulaires HTML destinés à l’utilisateur humain sur navigateur.

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

# =============================
# Page de connexion
# =============================
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard") 
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe invalide.")
    return render(request, "parking/login.html")


# =============================
# Page d'inscription
# =============================
def register_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Les mots de passe ne correspondent pas.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Compte créé avec succès. Connectez-vous.")
            return redirect("login")

    return render(request, "parking/register.html")


# =============================
# Déconnexion
# =============================
def logout_user(request):
    logout(request)
    return redirect("login")
