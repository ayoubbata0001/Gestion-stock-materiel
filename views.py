from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
import json
from .models import Client, Produit, Achat, Fournisseur

@login_required
def dashboard(request):
    clients = Client.objects.all()
    produits = Produit.objects.all()
    achats = Achat.objects.all()
    fournisseurs = Fournisseur.objects.all()

    stats = {
        'clients_count': clients.count(),
        'produits_count': produits.count(),
        'achats_count': achats.count(),
        'fournisseurs_count': fournisseurs.count(),
    }

    context = {
        'clients': clients,
        'produits': produits,
        'achats': achats,
        'fournisseurs': fournisseurs,
        'stats': stats,
    }

    return render(request, 'stock/dashboard.html', context)

# Vues pour les clients
@login_required
def edit_client(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.nom = request.POST.get('nom')
        client.prenom = request.POST.get('prenom')
        client.email = request.POST.get('email')
        client.adresse = request.POST.get('adresse')
        client.telephone = request.POST.get('telephone')
        client.save()
        return redirect('stock:dashboard')
    return render(request, 'stock/edit_client.html', {'client': client})

@login_required
@csrf_exempt
def delete_client(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        Client.objects.filter(id__in=ids).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
@csrf_exempt
def verify_client(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        clients = Client.objects.filter(id__in=ids)
        # Ajoutez ici votre logique de vérification
        return JsonResponse({'message': f'{len(clients)} client(s) vérifié(s) avec succès'})
    return JsonResponse({'success': False})

# Vues pour les produits
@login_required
def edit_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.reference = request.POST.get('reference')
        produit.designation = request.POST.get('designation')
        produit.prix = request.POST.get('prix')
        produit.quantite = request.POST.get('quantite')
        produit.fournisseur_id = request.POST.get('fournisseur')
        produit.save()
        return redirect('stock:dashboard')
    return render(request, 'stock/edit_produit.html', {'produit': produit, 'fournisseurs': Fournisseur.objects.all()})

@login_required
@csrf_exempt
def delete_produit(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        Produit.objects.filter(id__in=ids).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
@csrf_exempt
def verify_produit(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        produits = Produit.objects.filter(id__in=ids)
        # Ajoutez ici votre logique de vérification
        return JsonResponse({'message': f'{len(produits)} produit(s) vérifié(s) avec succès'})
    return JsonResponse({'success': False})

# Vues pour les achats
@login_required
def edit_achat(request, pk):
    achat = get_object_or_404(Achat, pk=pk)
    if request.method == 'POST':
        achat.date_achat = request.POST.get('date_achat')
        achat.quantite = request.POST.get('quantite')
        achat.client_id = request.POST.get('client')
        achat.produit_id = request.POST.get('produit')
        achat.save()
        return redirect('stock:dashboard')
    return render(request, 'stock/edit_achat.html', {
        'achat': achat,
        'clients': Client.objects.all(),
        'produits': Produit.objects.all()
    })

@login_required
@csrf_exempt
def delete_achat(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        Achat.objects.filter(id__in=ids).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
@csrf_exempt
def verify_achat(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        achats = Achat.objects.filter(id__in=ids)
        # Ajoutez ici votre logique de vérification
        return JsonResponse({'message': f'{len(achats)} achat(s) vérifié(s) avec succès'})
    return JsonResponse({'success': False})

# Vues pour les fournisseurs
@login_required
def edit_fournisseur(request, pk):
    fournisseur = get_object_or_404(Fournisseur, pk=pk)
    if request.method == 'POST':
        fournisseur.libelle = request.POST.get('libelle')
        fournisseur.email = request.POST.get('email')
        fournisseur.telephone = request.POST.get('telephone')
        fournisseur.adresse = request.POST.get('adresse')
        fournisseur.save()
        return redirect('stock:dashboard')
    return render(request, 'stock/edit_fournisseur.html', {'fournisseur': fournisseur})

@login_required
@csrf_exempt
def delete_fournisseur(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        Fournisseur.objects.filter(id__in=ids).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
@csrf_exempt
def verify_fournisseur(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        fournisseurs = Fournisseur.objects.filter(id__in=ids)
        # Ajoutez ici votre logique de vérification
        return JsonResponse({'message': f'{len(fournisseurs)} fournisseur(s) vérifié(s) avec succès'})
    return JsonResponse({'success': False})

# Vues existantes pour l'ajout
@csrf_exempt
@login_required
def add_client(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email')
        adresse = request.POST.get('adresse')
        telephone = request.POST.get('telephone')

        Client.objects.create(
            nom=nom,
            prenom=prenom,
            email=email,
            adresse=adresse,
            telephone=telephone
        )
    return redirect('stock:dashboard')

@csrf_exempt
@login_required
def add_fournisseur(request):
    if request.method == 'POST':
        libelle = request.POST.get('libelle')
        telephone = request.POST.get('telephone')
        email = request.POST.get('email')
        adresse = request.POST.get('adresse')

        Fournisseur.objects.create(
            libelle=libelle,
            telephone=telephone,
            email=email,
            adresse=adresse
        )
    return redirect('stock:dashboard')

@csrf_exempt
@login_required
def add_produit(request):
    if request.method == 'POST':
        reference = request.POST.get('reference')
        prix = request.POST.get('prix')
        designation = request.POST.get('designation')
        quantite = request.POST.get('quantite')
        fournisseur_id = request.POST.get('fournisseur')

        fournisseur = Fournisseur.objects.get(id=fournisseur_id)

        Produit.objects.create(
            reference=reference,
            prix=prix,
            designation=designation,
            quantite=quantite,
            fournisseur=fournisseur
        )
    return redirect('stock:dashboard')

@csrf_exempt
@login_required
def add_achat(request):
    if request.method == 'POST':
        date_achat = request.POST.get('date_achat')
        quantite = request.POST.get('quantite')
        client_id = request.POST.get('client')
        produit_id = request.POST.get('produit')

        client = Client.objects.get(id=client_id)
        produit = Produit.objects.get(id=produit_id)

        Achat.objects.create(
            date_achat=date_achat,
            quantite=quantite,
            client=client,
            produit=produit
        )
    return redirect('stock:dashboard')







