from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def autenticacion(request):
    if request.method == 'POST':
        usuario_form = request.POST.get('username')
        password_form = request.POST.get('password')
        
        if usuario_form and password_form:
            usuario = authenticate(request, username=usuario_form, password=password_form)
            if usuario is not None:
                login(request, usuario)  # 1. Guarda la sesión del usuario
                return redirect('inicio')  # 2. Redirige a la vista 'inicio'
            else:
                # Opcional: puedes enviar el error a tu HTML en vez de usar HttpResponse
                return render(request, 'app_autenticacion/autenticacion.html', {
                    'error': 'Credenciales inválidas. Por favor, intente de nuevo.'
                })

    return render(request, 'app_autenticacion/autenticacion.html')

def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')

@login_required
def inicio(request):
    # 3. Carga el archivo HTML avanzado en lugar del HttpResponse
    return render(request, 'app_autenticacion/inicio.html')
