from django.urls import path
from . import views
urlpatterns = [path('', views.home, name='home'), path('about/', views.about, name='about'), path('reports/a/', views.submit, {'variant': 'A'}, name='baseline'), path('reports/b/', views.submit, {'variant': 'B'}, name='variant'), path('lookup/', views.lookup, name='lookup'), path('survey/', views.survey, name='survey')]
