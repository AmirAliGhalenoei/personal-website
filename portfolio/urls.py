from django.urls import path
from .import views

urlpatterns = [
    path("header/", views.HeaderView.as_view()),
    path("about/", views.AboutMeView.as_view()),
    path("collaboration/", views.CollaborationView.as_view()),
    path("portfolio/", views.PortfolioView.as_view()),
]
