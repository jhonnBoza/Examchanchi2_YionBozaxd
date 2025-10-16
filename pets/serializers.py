from rest_framework import serializers
from .models import Pet, Owner


class OwnerSerializer(serializers.ModelSerializer):
    """
    Serializer para el modelo Owner
    """
    pets_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Owner
        fields = [
            'id', 'name', 'phone', 'email', 'address', 
            'pets_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_pets_count(self, obj):
        """Retorna el número de mascotas que tiene el dueño"""
        return obj.pets.count()


class PetSerializer(serializers.ModelSerializer):
    """
    Serializer para el modelo Pet con información del dueño
    """
    owner_name = serializers.CharField(source='owner.name', read_only=True)
    owner_phone = serializers.CharField(source='owner.phone', read_only=True)
    species_display = serializers.CharField(source='get_species_display', read_only=True)
    
    class Meta:
        model = Pet
        fields = [
            'id', 'name', 'species', 'species_display', 'breed', 'age', 
            'weight', 'color', 'owner', 'owner_name', 'owner_phone',
            'is_vaccinated', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_age(self, value):
        """Validación personalizada para la edad"""
        if value < 0:
            raise serializers.ValidationError("La edad no puede ser negativa")
        if value > 30:
            raise serializers.ValidationError("La edad no puede ser mayor a 30 años")
        return value

    def validate_weight(self, value):
        """Validación personalizada para el peso"""
        if value is not None and value <= 0:
            raise serializers.ValidationError("El peso debe ser mayor a 0")
        return value


class PetListSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para listar mascotas
    """
    owner_name = serializers.CharField(source='owner.name', read_only=True)
    species_display = serializers.CharField(source='get_species_display', read_only=True)
    
    class Meta:
        model = Pet
        fields = [
            'id', 'name', 'species', 'species_display', 'breed', 'age', 
            'owner_name', 'is_vaccinated', 'created_at'
        ]


class OwnerDetailSerializer(serializers.ModelSerializer):
    """
    Serializer detallado para Owner que incluye sus mascotas
    """
    pets = PetListSerializer(many=True, read_only=True)
    pets_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Owner
        fields = [
            'id', 'name', 'phone', 'email', 'address', 
            'pets', 'pets_count', 'created_at', 'updated_at'
        ]

    def get_pets_count(self, obj):
        """Retorna el número de mascotas que tiene el dueño"""
        return obj.pets.count()



