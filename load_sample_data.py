#!/usr/bin/env python
"""
Script para cargar datos de ejemplo en la base de datos
"""
import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petcare_api.settings')
django.setup()

from django.core.management import call_command

def load_sample_data():
    """Carga los datos de ejemplo desde el archivo fixtures"""
    try:
        print("🔄 Cargando datos de ejemplo...")
        call_command('loaddata', 'pets/fixtures/sample_data.json')
        print("✅ Datos de ejemplo cargados exitosamente!")
        print("\n📊 Resumen de datos cargados:")
        print("   - 3 dueños")
        print("   - 6 mascotas")
        print("\n🌐 Puedes acceder a la API en: http://127.0.0.1:8000/api/")
        print("📖 Documentación en: http://127.0.0.1:8000/swagger/")
    except Exception as e:
        print(f"❌ Error al cargar los datos: {e}")
        sys.exit(1)

if __name__ == "__main__":
    load_sample_data()
