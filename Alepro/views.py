from django.contrib.auth import decorators
from django.http import HttpResponse


def home(request): #primera vista de django (funcion) q

    return HttpResponse("Hello World") #respuesta en texto plano



def despedida(request):
    
    return HttpResponse("Adios")