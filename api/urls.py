from django.urls import path

from . import views

urlpatterns = [
    #Tasks
    path('tasks/', views.get_tasks, name='get_all_tasks'),
    path('task/<str:id>', views.get_task_by_id, name='get_task_by_id'),
    path('create_task/', views.create_task, name='create_task'),
    path('update_task/<str:id>', views.update_task, name='update_task'),
    path('delete_task/<str:id>', views.delete_task, name='delete_task'),

    #Categories
    path('categories/', views.get_categories, name='get_all_categories'),
    path('categories/<str:id>', views.get_category_by_id, name='get_category_by_id'),
    path('create_category/', views.create_category, name='create_category'),
    path('update_category/<str:id>', views.update_category, name='update_category'),
    path('delete_category/<str:id>', views.delete_category, name='delete_category')
]
