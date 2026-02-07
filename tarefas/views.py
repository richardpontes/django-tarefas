from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa
from .forms import TarefaForm

def home(request):
    tarefas = Tarefa.objects.all()
    concluidas = Tarefa.objects.filter(concluida=True).count()
    
    contexto = {
        'nome': 'Richard',
        'curso': 'Django',
        'tarefas': tarefas,
        'concluidas': concluidas
    }
    return render(request, 'tarefas/home.html', contexto)

def sobre(request):
    contexto = {
        'titulo': 'Sobre este projeto',
        'descricao': 'Este é um app de gerenciamento de tarefas feito com Django!'
    }
    return render(request, 'tarefas/sobre.html', contexto)

def nova_tarefa(request):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TarefaForm()
    
    return render(request, 'tarefas/nova_tarefa.html', {'form': form})

def editar_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)
    
    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TarefaForm(instance=tarefa)
    
    return render(request, 'tarefas/editar_tarefa.html', {'form': form, 'tarefa': tarefa})

def deletar_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)
    
    if request.method == 'POST':
        tarefa.delete()
        return redirect('home')
    
    return render(request, 'tarefas/deletar_tarefa.html', {'tarefa': tarefa})