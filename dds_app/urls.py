from django.urls import path

from . import views

urlpatterns = [
    path('', views.transaction_list, name='transaction_list'),
    path('transactions/create/', views.transaction_create, name='transaction_create'),
    path('transactions/<int:pk>/edit/', views.transaction_edit, name='transaction_edit'),
    path('transactions/<int:pk>/delete/', views.transaction_delete, name='transaction_delete'),

    path('references/', views.references, name='references'),
    path('references/status/create/', views.status_create, name='status_create'),
    path('references/status/<int:pk>/delete/', views.status_delete, name='status_delete'),
    path('references/type/create/', views.type_create, name='type_create'),
    path('references/type/<int:pk>/delete/', views.type_delete, name='type_delete'),
    path('references/category/create/', views.category_create, name='category_create'),
    path('references/category/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('references/subcategory/create/', views.subcategory_create, name='subcategory_create'),
    path('references/subcategory/<int:pk>/delete/', views.subcategory_delete, name='subcategory_delete'),
]
