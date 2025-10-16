from django.core.management.base import BaseCommand
from django.db import connection
from django.db import models
from pets.models import Owner, Pet


class Command(BaseCommand):
    help = 'Reinicia los IDs de las tablas para que sean secuenciales'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Reiniciar secuencia de IDs para Owner
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='pets_owner'")
            self.stdout.write(
                self.style.SUCCESS('✅ Secuencia de IDs de Owner reiniciada')
            )
            
            # Reiniciar secuencia de IDs para Pet
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='pets_pet'")
            self.stdout.write(
                self.style.SUCCESS('✅ Secuencia de IDs de Pet reiniciada')
            )
            
            # Actualizar el contador de secuencia basado en el máximo ID existente
            max_owner_id = Owner.objects.aggregate(max_id=models.Max('id'))['max_id'] or 0
            if max_owner_id > 0:
                cursor.execute(f"INSERT INTO sqlite_sequence (name, seq) VALUES ('pets_owner', {max_owner_id})")
                self.stdout.write(f'✅ Contador de Owner establecido en {max_owner_id}')
            
            max_pet_id = Pet.objects.aggregate(max_id=models.Max('id'))['max_id'] or 0
            if max_pet_id > 0:
                cursor.execute(f"INSERT INTO sqlite_sequence (name, seq) VALUES ('pets_pet', {max_pet_id})")
                self.stdout.write(f'✅ Contador de Pet establecido en {max_pet_id}')
        
        self.stdout.write(
            self.style.SUCCESS('🎉 ¡IDs reiniciados exitosamente!')
        )
