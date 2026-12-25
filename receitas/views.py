from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
    return render(request, 'receitas/home.html', status=204, context={
        'name':'Kauan'
    })

def sobre(request):
    return HttpResponse("Sobre")

def contato(request):
    return render(request, 'receitas/contato.html')