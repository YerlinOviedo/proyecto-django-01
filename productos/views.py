from django.http import HttpResponse, JsonResponse

def inicio(request):
    return HttpResponse('<h1>Hello Django!</h1>')

def data(request):
    return HttpResponse('No se que poner')

def api_productos(request):
    if request.method == 'GET':
        datos=[
            {'id':1, 'nombre':'Teclado'},
            {'id':2, 'nombre':'Mouse'},
        ]
        return JsonResponse(datos, safe=False)
    return JsonResponse(
        {'error':'Metodo no permitido'},
        status=405
    )