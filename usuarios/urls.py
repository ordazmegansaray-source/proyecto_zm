from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    path('', lambda request: redirect('login'), name='home'),

    path('registro/', views.registro, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.cerrar_sesion, name='logout'),

    path('registrar-usuario/', views.registrar_usuario, name='registrar_usuario'),
path('usuarios/', views.listar_usuarios, name='listar_usuarios'),

path('usuarios/editar/<int:id>/',views.editar_usuario,name='editar_usuario'),
path('consultar-usuarios/',views.consultar_usuarios,name='consultar_usuarios'),

path('usuarios/eliminar/<int:id>/',views.eliminar_usuario,name='eliminar_usuario'),

]

