from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('tarefas/', include(('tarefas.urls', 'tarefas'), namespace='tarefas'),
    ),
    path('usuarios/', include('usuarios.urls')),
    path('', RedirectView.as_view(url='/usuarios/login/')),
]