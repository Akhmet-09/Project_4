from django.http import HttpResponse
def geometry(request):
    return HttpResponse("You can not get A+ without a solid foundation in geometry ")
def cos(request):
    return HttpResponse('At 90 degree cos is 0')
def sin(request):
    return HttpResponse('At 120 degres sin is 3/2')
def tg(request):
    return HttpResponse('Tg is sin/cos')
def ctg(request):
    return HttpResponse('Ctg is cos/sin')

