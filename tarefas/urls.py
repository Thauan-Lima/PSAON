from django.urls import path

from . import views


app_name = "tarefas"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path(
        "tarefas/",
        views.listar_avaliacoes,
        name="listar_tarefas",
    ),
    path(
        "tarefas/criar/",
        views.criar_avaliacao,
        name="criar_tarefa",
    ),
    path(
        "tarefas/<int:pk>/",
        views.detalhar_avaliacao,
        name="detalhar_tarefa",
    ),
    path(
        "tarefas/<int:pk>/editar/",
        views.editar_avaliacao,
        name="editar_tarefa",
    ),
    path(
        "tarefas/<int:pk>/excluir/",
        views.excluir_avaliacao,
        name="excluir_tarefa",
    ),

    path(
        "tarefas/<int:tarefa_pk>/questoes/criar/",
        views.criar_questao,
        name="criar_questao",
    ),
    path(
        "tarefas/<int:tarefa_pk>/questoes/<int:pk>/editar/",
        views.editar_questao,
        name="editar_questao",
    ),
    path(
        "tarefas/<int:tarefa_pk>/questoes/<int:pk>/excluir/",
        views.excluir_questao,
        name="excluir_questao",
    ),
    path(
        "tarefas/<int:tarefa_pk>/questoes/<int:questao_pk>/responder/",
        views.responder_questao,
        name="responder_questao",
    ),
]