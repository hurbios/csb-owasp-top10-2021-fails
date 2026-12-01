from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login, name="login"),
    path("logout", views.logout, name="logout"),
    path("new-user", views.new_user, name="new-user"),
    path("note", views.note, name="note"),
]
