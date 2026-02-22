from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        confirm = request.POST['confirm']

        if password != confirm:
            messages.error(request, "Mots de passe non identiques")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Utilisateur existe déjà")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, "Compte créé avec succès")
            return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Identifiants incorrects")

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def secure_view(request):
    return Response({
        "message": "Accès autorisé",
        "user": request.user.username,
        "role": request.user.profile.role
    })
