from django.urls import path
from . import views

app_name = 'stock'

urlpatterns = [
    path('', views.dashboard, name='home'),  # ajout du nom 'home'
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # URLs pour les clients
    path('add-client/', views.add_client, name='add_client'),
    path('client/edit/<int:pk>/', views.edit_client, name='edit_client'),
    path('client/delete/', views.delete_client, name='delete_client'),
    path('client/verify/', views.verify_client, name='verify_client'),
    
    # URLs pour les produits
    path('add-produit/', views.add_produit, name='add_produit'),
    path('produit/edit/<int:pk>/', views.edit_produit, name='edit_produit'),
    path('produit/delete/', views.delete_produit, name='delete_produit'),
    path('produit/verify/', views.verify_produit, name='verify_produit'),
    
    # URLs pour les achats
    path('add-achat/', views.add_achat, name='add_achat'),
    path('achat/edit/<int:pk>/', views.edit_achat, name='edit_achat'),
    path('achat/delete/', views.delete_achat, name='delete_achat'),
    path('achat/verify/', views.verify_achat, name='verify_achat'),
    
    # URLs pour les fournisseurs
    path('add-fournisseur/', views.add_fournisseur, name='add_fournisseur'),
    path('fournisseur/edit/<int:pk>/', views.edit_fournisseur, name='edit_fournisseur'),
    path('fournisseur/delete/', views.delete_fournisseur, name='delete_fournisseur'),
    path('fournisseur/verify/', views.verify_fournisseur, name='verify_fournisseur'),
]

