from django.shortcuts import render, redirect, get_object_or_404
from calendarioApp.forms import TipoForms, EventoForms, NivelForms
from calendarioApp.models import Tipo, Evento, Nivel

# Create your views here.

def index(request):
    tipos = Tipo.objects.all()
    form = TipoForms()
    if request.method == 'POST':
        form = TipoForms(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            obj.save()
            form = TipoForms()
    return render(request, 'calendario/index.html', {"form": form, "tipos": tipos})

def new_nivel(request):
    niveis = Nivel.objects.all()
    form1 = NivelForms()
    if request.method == 'POST':
        form1 = NivelForms(request.POST, request.FILES)
        if form1.is_valid():
            obj = form1.save()
            obj.save()
            form1 = NivelForms()
    return render(request, 'calendario/new_nivel.html', {"form1": form1, "niveis": niveis})

def editar_nivel(request, id):
    nivel = get_object_or_404(Nivel, pk=id)
    form = NivelForms(instance=nivel)
    niveis = Nivel.objects.all()
    if(request.method == "POST"):
        form = NivelForms(request.POST, request.FILES, instance=nivel)
        if form.is_valid():
            form.save()
            return redirect('new_nivel')
        else:
            return render(request, 'calendario/editar_nivel.html', {'form': form, 'nivel': nivel, 'niveis': niveis})
    else:
        return render(request, 'calendario/editar_nivel.html', {'form': form, 'nivel': nivel, 'niveis': niveis})

def new_evento(request):
    eventos = Evento.objects.all()
    form1 = EventoForms()
    if request.method == 'POST':
        form1 = EventoForms(request.POST, request.FILES)
        if form1.is_valid():
            obj = form1.save()
            obj.save()
            form1 = EventoForms()
    return render(request, 'calendario/new_evento.html', {"form1": form1, "eventos": eventos})

def editar_evento(request, id):
    evento = get_object_or_404(Evento, pk=id)
    form = EventoForms(instance=evento)
    eventos = Evento.objects.all()
    if(request.method == "POST"):
        form = EventoForms(request.POST, request.FILES, instance=evento)
        if form.is_valid():
            form.save()
            return redirect('new_evento')
        else:
            return render(request, 'calendario/editar_evento.html', {'form': form, 'evento': evento, 'eventos': eventos})
    else:
        return render(request, 'calendario/editar_evento.html', {'form': form, 'evento': evento, 'eventos': eventos})

def editar_tipo(request, id):
    tipo = get_object_or_404(Tipo, pk=id)
    form = TipoForms(instance=tipo)
    tipos = Tipo.objects.all()
    if(request.method == "POST"):
        form = TipoForms(request.POST, request.FILES, instance=tipo)
        if form.is_valid():
            form.save()
            return redirect('index')
        else:
            return render(request, 'calendario/editar_tipo.html', {'form': form, 'tipo': tipo, 'tipos': tipos})
    else:
        return render(request, 'calendario/editar_tipo.html', {'form': form, 'tipo': tipo, 'tipos': tipos})


