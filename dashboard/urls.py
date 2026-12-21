from django.urls import path

from . import views


urlpatterns = [
    path('', views.owner_dashboard, name='owner-dashboard'),
    path('traffic/', views.daily_history, name='owner-daily-history'),
    path('login/', views.owner_login, name='owner-login'),
    path('logout/', views.owner_logout, name='owner-logout'),
    path('products/add/', views.add_product, name='owner-product-add'),
    path('products/<int:product_id>/edit/', views.edit_product, name='owner-product-edit'),
    path('products/<int:product_id>/toggle-sold-out/', views.toggle_sold_out, name='owner-product-toggle-sold-out'),
    path('orders/<int:order_id>/status/', views.update_order_status, name='owner-order-status'),
]
