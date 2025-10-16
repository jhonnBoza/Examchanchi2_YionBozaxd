from django.contrib import admin
from .models import Pet, Owner


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'pets_count', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'phone', 'email']
    readonly_fields = ['created_at', 'updated_at']
    
    def pets_count(self, obj):
        return obj.pets.count()
    pets_count.short_description = 'Número de Mascotas'


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'species', 'breed', 'age', 'owner', 'is_vaccinated', 'created_at']
    list_filter = ['species', 'is_vaccinated', 'created_at', 'owner']
    search_fields = ['name', 'breed', 'owner__name']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_vaccinated']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'species', 'breed', 'age', 'weight', 'color')
        }),
        ('Dueño', {
            'fields': ('owner',)
        }),
        ('Salud', {
            'fields': ('is_vaccinated', 'notes')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )