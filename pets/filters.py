import django_filters
from .models import Pet, Owner


class PetFilter(django_filters.FilterSet):
    """
    Filtros personalizados para el modelo Pet
    """
    name = django_filters.CharFilter(lookup_expr='icontains')
    species = django_filters.ChoiceFilter(choices=Pet.SPECIES_CHOICES)
    breed = django_filters.CharFilter(lookup_expr='icontains')
    color = django_filters.CharFilter(lookup_expr='icontains')
    owner_name = django_filters.CharFilter(field_name='owner__name', lookup_expr='icontains')
    min_age = django_filters.NumberFilter(field_name='age', lookup_expr='gte')
    max_age = django_filters.NumberFilter(field_name='age', lookup_expr='lte')
    is_vaccinated = django_filters.BooleanFilter()
    min_weight = django_filters.NumberFilter(field_name='weight', lookup_expr='gte')
    max_weight = django_filters.NumberFilter(field_name='weight', lookup_expr='lte')

    class Meta:
        model = Pet
        fields = [
            'name', 'species', 'breed', 'color', 'owner_name', 
            'min_age', 'max_age', 'is_vaccinated', 'min_weight', 'max_weight'
        ]


class OwnerFilter(django_filters.FilterSet):
    """
    Filtros personalizados para el modelo Owner
    """
    name = django_filters.CharFilter(lookup_expr='icontains')
    phone = django_filters.CharFilter(lookup_expr='icontains')
    email = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Owner
        fields = ['name', 'phone', 'email']
