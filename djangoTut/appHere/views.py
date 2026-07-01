from django.shortcuts import render
from .models import appHereVariety
from django.shortcuts import get_object_or_404

# Create your views here.
def all_appHere(request):
    appHeres = appHereVariety.objects.all()
    return render(request, 'appHere/all_appHere.html',{'appHere':appHeres})


def appHere_detail(request, appHere_id):
    appHere = get_object_or_404(appHereVariety,pk=appHere_id)
    return render(request, 'appHere/appHere_detail.html',{'appHere':appHere})
