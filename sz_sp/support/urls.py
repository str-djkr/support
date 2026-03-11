from django.urls import path
from . import views

app_name = 'support'

urlpatterns = [
    # Головна сторінка - список категорій
    path('', views.CategoryListView.as_view(), name='home'),

    # Список всіх проблем
    path('problems/', views.ProblemListView.as_view(), name='problem_list'),

    # Проблеми за категорією
    path('problems/category/<slug:category_slug>/',
         views.ProblemListView.as_view(),
         name='problem_list_by_category'),

    # Детальна сторінка проблеми
    path('problem/<slug:problem_slug>/',
         views.ProblemDetailView.as_view(),
         name='problem_detail'),

    # Пошук
    path('search/', views.search_problems, name='search'),
    path('test/', views.test_view, name='test'),
    path('debug-urls/', views.debug_urls, name='debug_urls'),
]