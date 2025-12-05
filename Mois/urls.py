from django.urls import path

from Mois import views

urlpatterns = [
    path("Mois/", views.temp_here, name="temp_here"),
    path("Mois/discover", views.temp_somewhere, name="temp_somewhere")
]