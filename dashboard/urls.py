from django.urls import path
from . import views
from .research import research
urlpatterns = [path('research/', research, name='research')]
urlpatterns += [path('', views.index, name='dashboard'), path('reports/', views.report_list, name='report_list'), path('reports/<int:pk>/', views.detail, name='report_detail'), path('lessons/', views.lessons, name='lessons'), path('experiments/', views.experiments, name='experiments'), path('figures/<slug:name>/', views.figure, name='figure')]
urlpatterns += [path('paper/', views.paper_experiments, name='paper_experiments'), path('paper/figures/<slug:name>/', views.paper_figure, name='paper_figure')]
