from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('start/', views.start_quiz, name='start_quiz'),
    path('quiz/', views.quiz, name='quiz'),
    path('submit/', views.submit, name='submit'),
    path('recommendations/', views.recommendations, name='recommendations'),
    path('q_table/', views.view_q_table, name='view_q_table'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("cluster/", views.clustering_recommendations, name="cluster"),
    path("clusters/visual/", views.cluster_visual, name="cluster_visual"),

]