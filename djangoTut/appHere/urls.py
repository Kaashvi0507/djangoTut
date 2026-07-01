from django.urls import path
from . import views
##localhost:8000/appHere
urlpatterns = [
    
    path('',views.all_appHere,name='all_appHere'),
    path('<int:appHere_id>/',views.appHere_detail,name='appHere_detail'),
    
]
