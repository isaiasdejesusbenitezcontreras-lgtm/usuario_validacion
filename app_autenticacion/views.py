from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

# Create your views here.

def autenticacion(request):
    if request.method == 'POST':
        usuario= request.POST.get('username')
        password = request.POST.get('password')
        if usuario and password:
            usuario = authenticate(request, username=usuario, password=password)
            if usuario: 
                return HttpResponse(f"Bienvenido, {usuario.username}! su correo es {usuario.email}")
            else:
                return HttpResponse("Credenciales ivalidas. por favor, intente de nuevo.")

    return render(request,'app_autenticacion/autenticacion.html')

def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')

@login_required
def inicio(request):
    return HttpResponse('<h1><center>Bienvenido escoja una opción </center></h1>')

