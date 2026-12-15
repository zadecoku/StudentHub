from django.urls import path

from apps.pages import views

app_name = "pages"

urlpatterns = [
    path("", views.LandingView.as_view(), name="landing"),
    path("design/", views.design_preview, name="design-preview"),
]
