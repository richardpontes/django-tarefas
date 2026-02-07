from django.shortcuts import render
from .models import Tarefa # <-- Pra poder se comunicar com o BD

def home(request):
    #novas linhas
    tarefas = Tarefa.objects.all()  # <-- Busca do banco
    concluidas = Tarefa.objects.filter(concluida=True).count()
    
    '''contexto = {
        'nome': 'Richard',
        'curso': 'Django',
        'tarefas': ['Estudar Python', 'Criar projeto Django', 'Aprender Templates'],
        'concluidas': 2
    }'''
    contexto = {
        'nome': 'Richard',
        'curso': 'Django',
        'tarefas': tarefas,  # <-- Não é mais lista fixa!
        'concluidas': concluidas
    }
    return render(request, 'tarefas/home.html', contexto)

def sobre(request):
    contexto = {
        'titulo': 'Sobre este projeto',
        'descricao': 'Este é um app de gerenciamento de tarefas feito com Django!'
    }
    return render(request, 'tarefas/sobre.html', contexto)