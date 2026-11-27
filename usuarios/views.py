from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import CadastroForms, LoginForms

def login(request):
    if request.method == 'POST':
        form = LoginForms(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            User.objects.create_user(
                first_name=dados['nome'],
                password=dados['senha']
            )
            return redirect('dashboard')
        else:
            form = LoginForms()
    return render(request, 'usuarios/login.html')

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForms(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            User.objects.create_user(
                username=dados['email'],
                email=dados['email'],
                first_name=dados['nome'],
                password=dados['senha']
            )
            return redirect('login')
    else:
        form = CadastroForms()
    return render(request, 'usuarios/cadastro.html', {'form': form})

def inicio(request):
    return render(request, 'tarefas/dashboard.html')
