from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
import random




# Create your views here.

def home(request):
    return render(request,'inicio.html')

def passgen(request):
    char= list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()')
    if request.GET.get('uppercase'):
        char.extend(list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
    if request.GET.get('digits'):
        char.extend(list('1234567890'))
    if request.GET.get('symbols'):
        char.extend(list('!@#$%^&*()'))
    
    length = int(request.GET.get('length', 10))
    password = ""
    for X in range(length):
        password += random.choice(char)

    return render(request, 'password.html', { 'password': password }
)

