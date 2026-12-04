from django.urls import path

from . import views


app_name = "tarefas"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path(
        "avaliacoes/",
        views.listar_avaliacoes,
        name="listar_avaliacoes",
    ),
    path(
        "avaliacoes/criar/",
        views.criar_avaliacao,
        name="criar_avaliacao",
    ),
    path(
        "avaliacoes/<int:pk>/",
        views.detalhar_avaliacao,
        name="detalhar_avaliacao",
    ),
    path(
        "avaliacoes/<int:pk>/editar/",
        views.editar_avaliacao,
        name="editar_avaliacao",
    ),
    path(
        "avaliacoes/<int:pk>/excluir/",
        views.excluir_avaliacao,
        name="excluir_avaliacao",
    ),

    path(
        "avaliacoes/<int:avaliacao_pk>/questoes/criar/",
        views.criar_questao,
        name="criar_questao",
    ),
    path(
        "avaliacoes/<int:avaliacao_pk>/questoes/<int:pk>/editar/",
        views.editar_questao,
        name="editar_questao",
    ),
    path(
        "avaliacoes/<int:avaliacao_pk>/questoes/<int:pk>/excluir/",
        views.excluir_questao,
        name="excluir_questao",
    ),
    path(
        "avaliacoes/<int:avaliacao_pk>/questoes/<int:questao_pk>/responder/",
        views.responder_questao,
        name="responder_questao",
    ),
]