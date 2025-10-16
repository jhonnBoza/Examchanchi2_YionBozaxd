# PetCare API

API REST para gestión de mascotas y dueños desarrollada con Django + Django REST Framework.

## Tecnologías

- Django 4.2.7
- Django REST Framework 3.14.0
- django-filter 23.3
- django-cors-headers 4.3.1
- drf-yasg 1.21.7
- SQLite

##  Instalación

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Aplicar migraciones
python manage.py makemigrations
python manage.py migrate

# 3. Cargar datos de ejemplo
python manage.py loaddata pets/fixtures/sample_data.json

# 4. Ejecutar servidor
python manage.py runserver
```

**URLs:**
- API: `http://127.0.0.1:8000/api/`
- Swagger: `http://127.0.0.1:8000/swagger/`

## 🔗 Endpoints

### Dueños (Owners)
```bash
GET    /api/owners/           # Listar dueños
POST   /api/owners/           # Crear dueño
GET    /api/owners/{id}/      # Obtener dueño
PUT    /api/owners/{id}/      # Actualizar dueño
DELETE /api/owners/{id}/      # Eliminar dueño
GET    /api/owners/{id}/pets/ # Mascotas del dueño
```

### Mascotas (Pets)
```bash
GET    /api/pets/             # Listar mascotas
POST   /api/pets/             # Crear mascota
GET    /api/pets/{id}/        # Obtener mascota
PUT    /api/pets/{id}/        # Actualizar mascota
DELETE /api/pets/{id}/        # Eliminar mascota
```

##  Búsqueda y Filtros

```bash
# Búsqueda general
GET /api/pets/?search=Max

# Filtros
GET /api/pets/?species=dog
GET /api/pets/?is_vaccinated=true
GET /api/pets/?min_age=1&max_age=5
GET /api/pets/?owner=1

# Ordenamiento
GET /api/pets/?ordering=-age
```

##  Ejemplos de Uso

### Crear dueño
```bash
curl -X POST "http://127.0.0.1:8000/api/owners/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jhon Boza",
    "phone": "+942312323",
    "email": "jhon@gmail.com"
  }'
```

### Crear mascota
```bash
curl -X POST "http://127.0.0.1:8000/api/pets/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Max",
    "species": "dog",
    "breed": "Golden Retriever",
    "age": 3,
    "owner": 1,
    "is_vaccinated": true
  }'
```

### Buscar mascotas
```bash
curl "http://127.0.0.1:8000/api/pets/?search=Max&species=dog"
```

## Endpoints Especiales

```bash
GET /api/pets/by_species/     # Estadísticas por especie
GET /api/pets/vaccinated/     # Mascotas vacunadas
GET /api/pets/young_pets/     # Mascotas jóvenes (< 2 años)
```

## Modelos

### Owner
- `id`, `name`, `phone`, `email`, `address`, `created_at`, `updated_at`

### Pet
- `id`, `name`, `species`, `breed`, `age`, `weight`, `color`, `owner`, `is_vaccinated`, `notes`, `created_at`, `updated_at`




Desarrollado con Django + DRF