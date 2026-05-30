from django.db import models

class Client(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100, blank=True, null=True)
    adresse = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}" if self.prenom else self.nom

class Produit(models.Model):
    reference = models.CharField(max_length=100)
    designation = models.CharField(max_length=255)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    quantite = models.PositiveIntegerField()
    fournisseur = models.ForeignKey('Fournisseur', on_delete=models.CASCADE)

    def __str__(self):
        return self.designation

class Achat(models.Model):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    date_achat = models.DateField()
    quantite = models.PositiveIntegerField()

    def __str__(self):
        return f"Achat de {self.quantite} {self.produit.nom} par {self.client.nom}"

class Fournisseur(models.Model):
    libelle = models.CharField(max_length=255, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    adresse = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.libelle

