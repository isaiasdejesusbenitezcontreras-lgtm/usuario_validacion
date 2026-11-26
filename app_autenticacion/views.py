from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import cache_control

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def autenticacion(request):
    if request.method == 'POST':
        usuario_form = request.POST.get('username')
        password_form = request.POST.get('password')
        
        if usuario_form and password_form:
            usuario = authenticate(request, username=usuario_form, password=password_form)
            if usuario is not None:
                login(request, usuario)
                return redirect('inicio')
            else:
                return render(request, 'app_autenticacion/autenticacion.html', {
                    'mensaje': 'Credenciales inválidas. Por favor, intente de nuevo.',
                    'exito': False
                })

    return render(request, 'app_autenticacion/autenticacion.html')

def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')

@login_required
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def inicio(request):
    return render(request, 'app_autenticacion/inicio.html')
