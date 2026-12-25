from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from documents import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", views.document_list, name="list"),
    path("<int:pk>/view/", views.view_document, name="view"),
    path("<int:pk>/download/", views.download_document, name="download"),
    path("<int:pk>/rename/", views.rename_document, name="rename"),
    path("<int:pk>/delete/", views.delete_document, name="delete"),
]
