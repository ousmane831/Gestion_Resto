from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from .models import Commande, Plat
# Create your views here.
def index(request):
    # Récupérer les plats du jour disponibles pour la page d'accueil (uniquement déjeuner)
    plats_du_jour = Plat.objects.filter(plat_du_jour=True, disponible=True, categorie='dejeuner')
    # Récupérer les plats du petit déjeuner disponibles
    plats_petit_dejeuner = Plat.objects.filter(categorie='petit_dejeuner', disponible=True)
    context = {
        'plats_du_jour': plats_du_jour,
        'plats_petit_dejeuner': plats_petit_dejeuner,
    }
    return render(request, 'Resto/index.html', context)

def about(request):
    return render(request, 'Resto/about.html')

def menu(request):
    # Récupérer les plats du jour disponibles (uniquement déjeuner)
    plats_du_jour = Plat.objects.filter(plat_du_jour=True, disponible=True, categorie='dejeuner')
    # Récupérer les plats du petit déjeuner disponibles
    plats_petit_dejeuner = Plat.objects.filter(categorie='petit_dejeuner', disponible=True)
    
    context = {
        'plats_du_jour': plats_du_jour,
        'plats_petit_dejeuner': plats_petit_dejeuner,
    }
    return render(request, 'Resto/menu.html', context)

def team(request):
    return render(request, 'Resto/team.html')

def contact(request):
    return render(request, 'Resto/contact.html')

def commander(request):
    if request.method == "POST":
        menu_nom = request.POST.get("menu")
        quantite_plat = request.POST.get("quantite_plat", "1")
        piment = request.POST.get("piment", "non")
        
        # Trouver le plat correspondant ou le créer s'il n'existe pas
        try:
            plat = Plat.objects.get(nom=menu_nom)
        except Plat.DoesNotExist:
            # Créer le plat s'il n'existe pas
            plat = Plat.objects.create(
                nom=menu_nom,
                description="Plat ajouté via commande",
                prix=2500,  # Prix par défaut
                categorie="dejeuner",
                disponible=True
            )
        
        Commande.objects.create(
            menu=plat,
            quantite=quantite_plat,
            type_pain="",  # Pas de pain pour le déjeuner
            piment=piment  # Option piment pour le petit déjeuner
        )

        return redirect("mes_commandes")
    
    return redirect("menu")

def mes_commandes(request):

    commandes = Commande.objects.all()

    return render(request, "Resto/order.html", {
        "commandes": commandes
    })



def modifier_commande(request, id):

    commande = get_object_or_404(Commande, id=id)

    if request.method == "POST":
        commande.quantite = request.POST.get("quantite")
        commande.save()

        return redirect("mes_commandes")

    return render(request, "Resto/modifier_commande.html", {"commande": commande})


def supprimer_commande(request, id):

    commande = get_object_or_404(Commande, id=id)

    commande.delete()

    return redirect("mes_commandes")


def admin_dashboard(request):
    """
    Vue pour le tableau de bord admin du restaurant
    """
    # Vérification simple du mot de passe admin
    if request.method == 'POST':
        password = request.POST.get('password')
        if password == 'chefadji123':  # Mot de passe simple pour le chef
            request.session['is_admin'] = True
            return render(request, 'Resto/admin_dashboard.html')
        else:
            return render(request, 'Resto/admin_login.html', {
                'error': 'Mot de passe incorrect'
            })
    
    # Vérifier si l'utilisateur est déjà authentifié
    if request.session.get('is_admin'):
        # Récupérer les vraies données
        plats = Plat.objects.all()
        commandes = Commande.objects.all()
        commandes_aujourdhui = Commande.objects.filter(
            date__date=request.GET.get('date', timezone.now().date())
        )
        
        # Créer des données de test si aucune commande n'existe
        if commandes.count() == 0:
            # Créer quelques plats de test si nécessaire
            if plats.count() == 0:
                # Plats de déjeuner
                plat1 = Plat.objects.create(
                    nom="Thiéboudienne",
                    description="Plat national sénégalais",
                    prix=2500,
                    categorie="dejeuner",
                    disponible=True,
                    plat_du_jour=True
                )
                plat2 = Plat.objects.create(
                    nom="Yassa Poulet",
                    description="Poulet mariné à l'oignon",
                    prix=2000,
                    categorie="dejeuner",
                    disponible=True,
                    plat_du_jour=True
                )
                plat3 = Plat.objects.create(
                    nom="Maffé",
                    description="Sauce arachide",
                    prix=2200,
                    categorie="dejeuner",
                    disponible=True,
                    plat_du_jour=False
                )
                
                # Plats de petit déjeuner
                plat4 = Plat.objects.create(
                    nom="Pain Chocolat",
                    description="Viennoiserie fraîche au chocolat",
                    prix=1150,
                    categorie="petit_dejeuner",
                    disponible=True,
                    plat_du_jour=False
                )
                plat5 = Plat.objects.create(
                    nom="Pain Beurre",
                    description="Viennoiserie fraîche au beurre",
                    prix=1000,
                    categorie="petit_dejeuner",
                    disponible=True,
                    plat_du_jour=False
                )
                plat6 = Plat.objects.create(
                    nom="Croissant",
                    description="Croissant frais et croustillant",
                    prix=1200,
                    categorie="petit_dejeuner",
                    disponible=True,
                    plat_du_jour=False
                )
                plat7 = Plat.objects.create(
                    nom="Pain Omelette",
                    description="Pain frais avec omelette",
                    prix=1300,
                    categorie="petit_dejeuner",
                    disponible=True,
                    plat_du_jour=False
                )
                
                plats = Plat.objects.all()
            
            # Créer des commandes de test
            plats_list = list(plats)
            if len(plats_list) >= 3:
                Commande.objects.create(
                    menu=plats_list[0],
                    quantite=2,
                    client_nom="Aliou Ba",
                    statut='en_attente'
                )
                Commande.objects.create(
                    menu=plats_list[1],
                    quantite=1,
                    client_nom="Fatou Fall",
                    statut='preparation'
                )
                Commande.objects.create(
                    menu=plats_list[2],
                    quantite=3,
                    client_nom="Mamadou Diop",
                    statut='validee'
                )
                Commande.objects.create(
                    menu=plats_list[0],
                    quantite=1,
                    client_nom="Awa Sow",
                    statut='annulee'
                )
            
            # Rafraîchir les commandes
            commandes = Commande.objects.all()
            commandes_aujourdhui = Commande.objects.filter(
                date__date=request.GET.get('date', timezone.now().date())
            )
        
        # Statistiques
        total_commandes_aujourdhui = commandes_aujourdhui.count()
        plats_disponibles = plats.filter(disponible=True).count()
        commandes_en_preparation = commandes.filter(statut='preparation').count()
        
        # Calculer le revenu du jour (uniquement commandes validées)
        commandes_validees_aujourdhui = Commande.objects.filter(
            date__date=request.GET.get('date', timezone.now().date()),
            statut='validee'
        )
        revenu_jour = sum(commande.menu.prix * commande.quantite for commande in commandes_validees_aujourdhui)
        
        # Calculer les plats populaires (basé sur le nombre de commandes validées)
        plats_populaires = []
        for plat in plats:
            nb_commandes = Commande.objects.filter(
                menu=plat,
                statut='validee'
            ).count()
            if nb_commandes > 0:
                plats_populaires.append({
                    'plat': plat,
                    'nb_commandes': nb_commandes
                })
        
        # Trier par nombre de commandes et prendre les 3 premiers
        plats_populaires = sorted(plats_populaires, key=lambda x: x['nb_commandes'], reverse=True)[:3]
        
        context = {
            'plats': plats,
            'commandes': commandes,
            'total_commandes_aujourdhui': total_commandes_aujourdhui,
            'plats_disponibles': plats_disponibles,
            'commandes_en_preparation': commandes_en_preparation,
            'commandes_recentes': commandes[:5],
            'revenu_jour': revenu_jour,
            'plats_populaires': plats_populaires,
        }
        
        # Calculer les totaux pour chaque commande
        for commande in commandes:
            commande.total = commande.menu.prix * commande.quantite
        
        return render(request, 'Resto/admin_dashboard.html', context)
    
    # Sinon afficher la page de login
    return render(request, 'Resto/admin_login.html')


def admin_logout(request):
    """
    Déconnexion de l'interface admin
    """
    request.session.flush()
    return redirect('admin_dashboard')


def ajouter_plat(request):
    """
    Vue pour ajouter un nouveau plat
    """
    if not request.session.get('is_admin'):
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        nom = request.POST.get('nom')
        description = request.POST.get('description')
        prix = request.POST.get('prix')
        categorie = request.POST.get('categorie')
        disponible = request.POST.get('disponible') == 'on'
        plat_du_jour = request.POST.get('plat_du_jour') == 'on'
        image = request.FILES.get('image')
        
        Plat.objects.create(
            nom=nom,
            description=description,
            prix=prix,
            categorie=categorie,
            disponible=disponible,
            plat_du_jour=plat_du_jour,
            image=image
        )
        
        messages.success(request, f'Le plat "{nom}" a été ajouté avec succès!')
        return redirect('admin_dashboard')
    
    return render(request, 'Resto/ajouter_plat.html')


def modifier_plat(request, plat_id):
    """
    Vue pour modifier un plat existant
    """
    if not request.session.get('is_admin'):
        return redirect('admin_dashboard')
    
    plat = get_object_or_404(Plat, id=plat_id)
    
    if request.method == 'POST':
        plat.nom = request.POST.get('nom')
        plat.description = request.POST.get('description')
        plat.prix = request.POST.get('prix')
        plat.categorie = request.POST.get('categorie')
        plat.disponible = request.POST.get('disponible') == 'on'
        plat.plat_du_jour = request.POST.get('plat_du_jour') == 'on'
        
        # Gérer l'image si une nouvelle est uploadée
        image = request.FILES.get('image')
        if image:
            plat.image = image
        
        plat.save()
        
        messages.success(request, f'Le plat "{plat.nom}" a été modifié avec succès!')
        return redirect('admin_dashboard')
    
    return render(request, 'Resto/modifier_plat.html', {'plat': plat})


def supprimer_plat(request, plat_id):
    """
    Vue pour supprimer un plat
    """
    if not request.session.get('is_admin'):
        return redirect('admin_dashboard')
    
    plat = get_object_or_404(Plat, id=plat_id)
    plat.delete()
    
    messages.success(request, f'Le plat "{plat.nom}" a été supprimé avec succès!')
    return redirect('admin_dashboard')


def toggle_plat_du_jour(request, plat_id):
    """
    Vue pour activer/désactiver un plat du jour
    """
    if not request.session.get('is_admin'):
        return redirect('admin_dashboard')
    
    plat = get_object_or_404(Plat, id=plat_id)
    plat.plat_du_jour = not plat.plat_du_jour
    plat.save()
    
    statut = "activé" if plat.plat_du_jour else "désactivé"
    messages.success(request, f'Le plat "{plat.nom}" a été {statut} comme plat du jour!')
    return redirect('admin_dashboard')


def valider_commande(request, commande_id):
    """
    Vue pour valider une commande (comptabilisée dans le chiffre d'affaires)
    """
    if not request.session.get('is_admin'):
        return redirect('admin_dashboard')
    
    commande = get_object_or_404(Commande, id=commande_id)
    commande.statut = 'validee'
    commande.save()
    
    messages.success(request, f'La commande #{commande.id} a été validée et comptabilisée dans le chiffre d\'affaires!')
    return redirect('admin_dashboard')


def annuler_commande(request, commande_id):
    """
    Vue pour annuler une commande (non comptabilisée dans le chiffre d'affaires)
    """
    if not request.session.get('is_admin'):
        return redirect('admin_dashboard')
    
    commande = get_object_or_404(Commande, id=commande_id)
    commande.statut = 'annulee'
    commande.save()
    
    messages.warning(request, f'La commande #{commande.id} a été annulée et ne sera pas comptabilisée dans le chiffre d\'affaires.')
    return redirect('admin_dashboard')