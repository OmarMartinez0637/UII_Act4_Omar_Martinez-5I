from django.shortcuts import render

# Create your views here.

def index(request):
    menu_mcdonalds = [
        {"nombre": "Big Mac", "precio": 6.99},
        {"nombre": "Papas Fritas (Grandes)", "precio": 3.49},
        {"nombre": "McFlurry Oreo", "precio": 4.29},
    ]
    contexto = {'menu': menu_mcdonalds}
    return render(request, 'index.html', contexto)