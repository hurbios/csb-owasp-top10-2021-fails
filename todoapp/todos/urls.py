from django.urls import path

from . import views

urlpatterns = [
    path("", views.index_view, name="index_view"),
    path("login", views.login_view, name="login_view"),
    path("logout", views.logout_view, name="logout_view"),
    path("new-user", views.new_user, name="new_user"),
    path("note", views.note, name="note"),
]
