from django.urls import path
from . import views

urlpatterns = [
  path('posts/', views.BlogView.as_view()),
  path('posts/<int:id>/', views.BlogView.as_view()),
]