from django.db import models

# Create your models here.
class Plat(models.Model):
    nom = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.IntegerField()
    categorie = models.CharField(max_length=100, choices=[
        ('plats_principaux', 'Plats Principaux'),
        ('entrees', 'Entrées'),
        ('desserts', 'Desserts'),
        ('boissons', 'Boissons'),
    ])
    image = models.ImageField(upload_to='plats/', blank=True, null=True)
    disponible = models.BooleanField(default=True)
    plat_du_jour = models.BooleanField(default=False)
    date_ajout = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Plat"
        verbose_name_plural = "Plats"
        ordering = ['-date_ajout']
    
    def __str__(self):
        return self.nom


class Commande(models.Model):
    menu = models.ForeignKey(Plat, on_delete=models.CASCADE, related_name='commandes')
    quantite = models.IntegerField()
    type_pain = models.CharField(max_length=50, blank=True)
    piment = models.CharField(max_length=10, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=[
        ('en_attente', 'En attente'),
        ('preparation', 'En préparation'),
        ('pret', 'Prête'),
        ('livre', 'Livrée'),
    ], default='en_attente')
    client_nom = models.CharField(max_length=200, blank=True)
    
    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ['-date']
    
    def __str__(self):
        return f"Commande #{self.id} - {self.menu.nom}"