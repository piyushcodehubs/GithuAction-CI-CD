from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("buy/<int:id>/", views.buy, name="buy"),
    path("success/<int:id>/", views.success, name="success"),
]
