from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [path('favicon.ico', RedirectView.as_view(url='/static/favicon.svg', permanent=False)), path('admin/', admin.site.urls), path('dashboard/', include('dashboard.urls')), path('', include('reports.urls'))]
from reports.demo import demo
urlpatterns.insert(0, path('demo/', demo, name='manual_demo'))
