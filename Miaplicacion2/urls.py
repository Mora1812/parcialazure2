from django.urls import path
from . import views
urlpatterns = [
    path ("index/", views.casa,name="primero"),
    path ("pagina/", views.numero,name="segundo"),
]