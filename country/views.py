from django.http import HttpResponse


def Brazil(request):
    return HttpResponse("Brazil is well known for thier football stars")

def France(request):
    return HttpResponse("France has coffee and cakes")

def England(request):
    return HttpResponse("They are known for their big history ")
def Chile(request):
    return HttpResponse("They won the tournament of 2020 world cup ")


def Gana(request):
    return HttpResponse("They have best cars ")