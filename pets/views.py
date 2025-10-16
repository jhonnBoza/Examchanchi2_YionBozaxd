from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Max
from django.db import connection
from .models import Pet, Owner
from .serializers import (
    PetSerializer, PetListSerializer, 
    OwnerSerializer, OwnerDetailSerializer
)
from .filters import PetFilter


class OwnerViewSet(viewsets.ModelViewSet):
    """
    ViewSet para manejar el CRUD de dueños
    """
    queryset = Owner.objects.all()
    serializer_class = OwnerSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'phone', 'email']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']

    def reset_ids(self):
        """Reinicia los IDs para que sean secuenciales"""
        with connection.cursor() as cursor:
            # Reiniciar secuencia de IDs para Owner
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='pets_owner'")
            # Reiniciar secuencia de IDs para Pet
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='pets_pet'")
            
            # Actualizar contadores basados en IDs existentes
            max_owner_id = Owner.objects.aggregate(max_id=Max('id'))['max_id'] or 0
            if max_owner_id > 0:
                cursor.execute(f"INSERT INTO sqlite_sequence (name, seq) VALUES ('pets_owner', {max_owner_id})")
            
            max_pet_id = Pet.objects.aggregate(max_id=Max('id'))['max_id'] or 0
            if max_pet_id > 0:
                cursor.execute(f"INSERT INTO sqlite_sequence (name, seq) VALUES ('pets_pet', {max_pet_id})")


    def get_serializer_class(self):
        """Retorna el serializer apropiado según la acción"""
        if self.action == 'retrieve':
            return OwnerDetailSerializer
        return OwnerSerializer

    @action(detail=True, methods=['get'])
    def pets(self, request, pk=None):
        """
        Endpoint personalizado para obtener las mascotas de un dueño específico
        GET /owners/{id}/pets/
        """
        owner = self.get_object()
        pets = owner.pets.all()
        
        # Aplicar filtros de búsqueda si existen
        search = request.query_params.get('search', None)
        if search:
            pets = pets.filter(
                Q(name__icontains=search) | 
                Q(species__icontains=search) |
                Q(breed__icontains=search)
            )
        
        serializer = PetListSerializer(pets, many=True)
        return Response({
            'owner': OwnerSerializer(owner).data,
            'pets': serializer.data,
            'total_pets': pets.count()
        })


class PetViewSet(viewsets.ModelViewSet):
    """
    ViewSet para manejar el CRUD de mascotas
    """
    queryset = Pet.objects.select_related('owner').all()
    serializer_class = PetSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = PetFilter
    search_fields = ['name', 'species', 'breed', 'color', 'owner__name']
    ordering_fields = ['name', 'age', 'created_at', 'species']
    ordering = ['name']

    def reset_ids(self):
        """Reinicia los IDs para que sean secuenciales"""
        with connection.cursor() as cursor:
            # Reiniciar secuencia de IDs para Owner
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='pets_owner'")
            # Reiniciar secuencia de IDs para Pet
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='pets_pet'")
            
            # Actualizar contadores basados en IDs existentes
            max_owner_id = Owner.objects.aggregate(max_id=Max('id'))['max_id'] or 0
            if max_owner_id > 0:
                cursor.execute(f"INSERT INTO sqlite_sequence (name, seq) VALUES ('pets_owner', {max_owner_id})")
            
            max_pet_id = Pet.objects.aggregate(max_id=Max('id'))['max_id'] or 0
            if max_pet_id > 0:
                cursor.execute(f"INSERT INTO sqlite_sequence (name, seq) VALUES ('pets_pet', {max_pet_id})")


    def get_serializer_class(self):
        """Retorna el serializer apropiado según la acción"""
        if self.action == 'list':
            return PetListSerializer
        return PetSerializer

    def get_queryset(self):
        """
        Filtra las mascotas según los parámetros de búsqueda
        """
        queryset = super().get_queryset()
        
        # Filtro por especie
        species = self.request.query_params.get('species', None)
        if species:
            queryset = queryset.filter(species=species)
        
        # Filtro por dueño
        owner_id = self.request.query_params.get('owner', None)
        if owner_id:
            queryset = queryset.filter(owner_id=owner_id)
        
        # Filtro por edad mínima
        min_age = self.request.query_params.get('min_age', None)
        if min_age:
            try:
                queryset = queryset.filter(age__gte=int(min_age))
            except ValueError:
                pass
        
        # Filtro por edad máxima
        max_age = self.request.query_params.get('max_age', None)
        if max_age:
            try:
                queryset = queryset.filter(age__lte=int(max_age))
            except ValueError:
                pass
        
        # Filtro por vacunación
        is_vaccinated = self.request.query_params.get('is_vaccinated', None)
        if is_vaccinated is not None:
            queryset = queryset.filter(is_vaccinated=is_vaccinated.lower() == 'true')
        
        return queryset

    @action(detail=False, methods=['get'])
    def by_species(self, request):
        """
        Endpoint personalizado para obtener estadísticas por especie
        GET /pets/by_species/
        """
        from django.db.models import Count
        
        species_stats = Pet.objects.values('species').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'species_statistics': list(species_stats),
            'total_pets': Pet.objects.count()
        })

    @action(detail=False, methods=['get'])
    def vaccinated(self, request):
        """
        Endpoint personalizado para obtener solo mascotas vacunadas
        GET /pets/vaccinated/
        """
        vaccinated_pets = self.get_queryset().filter(is_vaccinated=True)
        serializer = self.get_serializer(vaccinated_pets, many=True)
        return Response({
            'vaccinated_pets': serializer.data,
            'count': vaccinated_pets.count()
        })

    @action(detail=False, methods=['get'])
    def young_pets(self, request):
        """
        Endpoint personalizado para obtener mascotas jóvenes (menos de 2 años)
        GET /pets/young_pets/
        """
        young_pets = self.get_queryset().filter(age__lt=2)
        serializer = self.get_serializer(young_pets, many=True)
        return Response({
            'young_pets': serializer.data,
            'count': young_pets.count()
        })