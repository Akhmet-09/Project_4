from django.http import HttpResponse
def fifa(request):
    return HttpResponse("Now you can play together with your friend in fifa")

def pubg(request):
    return HttpResponse("In pubg you can hunt animals ")

def block(request):
    return HttpResponse("This game is for just wasting the tim ")

def runner(request):
    return HttpResponse("this is a classic abd old game ")

def jumper(request):
    return HttpResponse("iN THIS GAME YOU HAVE TO ONLY jump")
