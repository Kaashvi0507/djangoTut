from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    ## return HttpResponse("Hello world, you are at djangoTut homepage")
    return render(request,'website/index.html')

def about(request):
    ## return HttpResponse("Hello world, you are at djangoTut about page")
    return render(request,'website/index2.html')

def contact(request):
    ## return HttpResponse("Hello world, you are at djangoTut contact page")
    return render(request,'website/index3.html')

