from django.shortcuts import render, redirect
# from django.contrib.auth import login
# from django.contrib.auth.forms import UserCreationForm
from .forms import CadastroForm
from django.contrib import messages

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        # form = UserCreationForm(request.POST) 
        # UserCreationForm = formulário de cadastro pronto do Django
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            # login(request, user)
            # login(request, user) = loga automaticamente após cadastro
            # return redirect('home')
            messages.success(request, f'Conta criada com sucesso para {username}! Faça login para continuar.')
            return redirect('login')
    else:
        form = CadastroForm()
        # form = UserCreationForm()
    
    return render(request, 'usuarios/cadastro.html', {'form': form})