from django.db import models
from UserApp.models import User    
from django.core.validators import RegexValidator, MaxValueValidator,MinValueValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

from django.http import JsonResponse


nom_validators=RegexValidator(
    regex=r'^[A-Za-z\s_-]+$', #r pour raw string cad ignorer les caractères d'échappement \s pour espace et - pour tiret
    # + pour indiquer que le motif peut se répéter une ou plusieurs fois
    message='Name must contain only letters, spaces, and hyphens.'

)


# Create your models here.

class Cours(models.Model):
    cours_id = models.AutoField(primary_key=True, unique=True, editable=False)

    nom = models.CharField(max_length=100,validators=[nom_validators])

    description=models.TextField(max_length=200)


    date=models.DateField()

    HeureDebut=models.TimeField()

    HeureFin=models.TimeField()
    
    capaciteMax=models.PositiveBigIntegerField(default=10, validators= [MinValueValidator(1), MaxValueValidator(15)])


    niveau=models.CharField(max_length=30,choices=[('Débutant', 'Débutant'), ('Intermédiaire', 'Intermédiaire'), ('Avancé', 'Avancé')], default="Débutant")


    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    def clean(self):
        super().clean()
        today = timezone.localdate()

        # 🔹 Vérifie si la date est dans le futur
        if self.date is not None and self.date < today:
            raise ValidationError("La date du cours doit être strictement postérieure à la date d’aujourd’hui.")

        # 🔹 Vérifie la cohérence des heures (si besoin)
        if self.HeureDebut and self.HeureFin and self.HeureDebut > self.HeureFin:
            raise ValidationError("L’heure de début doit être postérieure à l’heure de fin.")


