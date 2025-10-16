from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Owner(models.Model):
    """
    Modelo para representar a los dueños de las mascotas
    """
    id = models.AutoField(primary_key=True, verbose_name="ID")
    name = models.CharField(max_length=100, verbose_name="Nombre")
    phone = models.CharField(max_length=20, verbose_name="Teléfono")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    address = models.TextField(blank=True, null=True, verbose_name="Dirección")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")

    class Meta:
        verbose_name = "Dueño"
        verbose_name_plural = "Dueños"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Pet(models.Model):
    """
    Modelo para representar a las mascotas
    """
    id = models.AutoField(primary_key=True, verbose_name="ID")
    SPECIES_CHOICES = [
        ('dog', 'Perro'),
        ('cat', 'Gato'),
        ('bird', 'Ave'),
        ('fish', 'Pez'),
        ('rabbit', 'Conejo'),
        ('hamster', 'Hámster'),
        ('other', 'Otro'),
    ]

    name = models.CharField(max_length=100, verbose_name="Nombre")
    species = models.CharField(
        max_length=20, 
        choices=SPECIES_CHOICES, 
        verbose_name="Especie"
    )
    breed = models.CharField(max_length=100, blank=True, null=True, verbose_name="Raza")
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(30)],
        verbose_name="Edad (años)"
    )
    weight = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        blank=True, 
        null=True,
        verbose_name="Peso (kg)"
    )
    color = models.CharField(max_length=50, blank=True, null=True, verbose_name="Color")
    owner = models.ForeignKey(
        Owner, 
        on_delete=models.CASCADE, 
        related_name='pets',
        verbose_name="Dueño"
    )
    is_vaccinated = models.BooleanField(default=False, verbose_name="Vacunado")
    notes = models.TextField(blank=True, null=True, verbose_name="Notas")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")

    class Meta:
        verbose_name = "Mascota"
        verbose_name_plural = "Mascotas"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.get_species_display()}) - {self.owner.name}"