from django.shortcuts import render
from .models import Cours
from django.views.generic import ListView
from django.http import JsonResponse




class CoursListView( ListView):
    model=Cours
    context_object_name='liste_Cours'
    ordering=['date']
    template_name='Cours/liste_Cours.html'



def cours_events(request):
    events = []
    for c in Cours.objects.all():
        # Vérifie que date et heures sont présentes
        if c.date and c.HeureDebut and c.HeureFin:
            events.append({
                "id": c.cours_id,
                "title": c.nom,
                "start": f"{c.date}T{c.HeureDebut}",  # obligatoire pour FullCalendar
                "end": f"{c.date}T{c.HeureFin}",      # obligatoire
                "description": c.description,
                "capaciteMax": c.capaciteMax,
                "niveau": c.niveau,
            })
    return JsonResponse(events, safe=False)


from django.shortcuts import render

def calendrier_page(request):
    return render(request, "calendrier.html")
