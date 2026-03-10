from django.urls import path
from . views import *

urlpatterns = [
    path('', index , name = 'index'),
    path('about/', about , name = 'about'),
    path('menu/', menu , name = 'menu'),
    path('team/', team , name = 'team'),
    path("mes-commandes/", mes_commandes, name="mes_commandes"),
    path('contact/', contact , name = 'contact'),

    path("commander/", commander, name="commander"),
    
    path("modifier-commande/<int:id>/", modifier_commande, name="modifier_commande"),
    path("supprimer-commande/<int:id>/", supprimer_commande, name="supprimer_commande"),
    
    # URLs Admin Restaurant
    path('chef/', admin_dashboard, name="admin_dashboard"),
    path('chef/logout/', admin_logout, name="admin_logout"),
    
    # URLs de gestion des commandes
    path('valider-commande/<int:commande_id>/', valider_commande, name="valider_commande"),
    path('annuler-commande/<int:commande_id>/', annuler_commande, name="annuler_commande"),
    path('chef/ajouter-plat/', ajouter_plat, name="ajouter_plat"),
    path('chef/modifier-plat/<int:plat_id>/', modifier_plat, name="modifier_plat"),
    path('chef/supprimer-plat/<int:plat_id>/', supprimer_plat, name="supprimer_plat"),
    path('chef/toggle-plat-jour/<int:plat_id>/', toggle_plat_du_jour, name="toggle_plat_du_jour"),
]
