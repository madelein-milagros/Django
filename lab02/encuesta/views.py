from django.shortcuts import render, redirect

def formulario(request):
    contexto = {'titulo': 'Encuesta'}
    return render(request, 'encuesta/formulario.html', contexto)

def respuesta(request):
    if request.method != 'POST':
        return redirect('encuesta:formulario')

    nombre = request.POST.get('nombre', '')
    clave = request.POST.get('password', '')
    educacion = request.POST.get('educacion', '')
    nacionalidad = request.POST.get('nacionalidad', '')
    idiomas = request.POST.getlist('idiomas')
    correo = request.POST.get('email', '')
    website = request.POST.get('sitioweb', '')

    contexto = {
        'titulo': 'Respuesta',
        'nombre': nombre,
        'clave': clave,
        'educacion': educacion,
        'nacionalidad': nacionalidad,
        'idiomas': idiomas,
        'correo': correo,
        'website': website,
    }
    return render(request, 'encuesta/respuesta.html', contexto)
import math
from django.shortcuts import render

# Vista de la calculadora
def calculadora(request):
    ctx = {'titulo': 'Calculadora básica'}
    if request.method == 'POST':
        try:
            a = float(request.POST.get('a', '0'))
            b = float(request.POST.get('b', '0'))
            op = request.POST.get('operacion')

            if op == 'suma':
                res = a + b; sim = '+'; nombre = 'suma'
            elif op == 'resta':
                res = a - b; sim = '-'; nombre = 'resta'
            elif op == 'multiplicacion':
                res = a * b; sim = '×'; nombre = 'multiplicación'
            else:
                res = None; sim = '?'; nombre = 'operación'

            ctx.update({
                'a': a, 'b': b, 'resultado': res,
                'op_sim': sim, 'op_nombre': nombre,
                'show_result': True
            })
        except ValueError:
            ctx['error'] = 'Ingresa números válidos.'
    return render(request, 'encuesta/calculadora.html', ctx)


# Vista del cilindro
def cilindro(request):
    ctx = {'titulo': 'Volumen de un cilindro'}
    if request.method == 'POST':
        try:
            altura = float(request.POST.get('altura', '0'))
            diametro = float(request.POST.get('diametro', '0'))
            radio = diametro / 2.0
            volumen = math.pi * (radio ** 2) * altura
            ctx.update({
                'altura': altura, 'diametro': diametro,
                'volumen': volumen, 'show_result': True
            })
        except ValueError:
            ctx['error'] = 'Ingresa números válidos.'
    return render(request, 'encuesta/cilindro.html', ctx)

