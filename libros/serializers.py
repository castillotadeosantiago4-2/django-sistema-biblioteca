from rest_framework import serializers
from .models import Libro, Autor, Categoria, Editorial, Prestamo

# ----------------------------
# Serializer de Autor
# ----------------------------
class AutorSerializer(serializers.ModelSerializer):
    # Se asume que se definió un @property 'nombre_completo' en el modelo Autor
    nombre_completo = serializers.CharField(read_only=True)
    
    class Meta:
        model = Autor
        fields = ['id', 'nombre', 'apellido', 'nombre_completo', 
                  'nacionalidad', 'biografia', 'fecha_nacimiento']


# ----------------------------
# Serializer de Categoria
# ----------------------------
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion']


# ----------------------------
# Serializer de Editorial
# ----------------------------
class EditorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editorial
        fields = ['id', 'nombre', 'pais', 'sitio_web', 'fecha_fundacion']


# ----------------------------
# Serializer de Libro
# ----------------------------
class LibroSerializer(serializers.ModelSerializer):
    autor_nombre = serializers.CharField(source='autor.nombre_completo', read_only=True)
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    editorial_nombre = serializers.CharField(source='editorial.nombre', read_only=True)
    
    class Meta:
        model = Libro
        fields = [
            'id', 'titulo', 'isbn', 'descripcion', 'fecha_publicacion',
            'numero_paginas', 'idioma', 'stock_total', 'stock_disponible',
            'estado', 'autor', 'autor_nombre', 'categoria', 'categoria_nombre',
            'editorial', 'editorial_nombre', 'fecha_registro', 'ultima_actualizacion',
            'ubicacion_fisica'
        ]
        read_only_fields = ['fecha_registro', 'ultima_actualizacion']


# ----------------------------
# Serializer de Prestamo
# ----------------------------
class PrestamoSerializer(serializers.ModelSerializer):
    libro_titulo = serializers.CharField(source='libro.titulo', read_only=True)
    usuario_nombre = serializers.CharField(source='usuario.username', read_only=True)
    
    class Meta:
        model = Prestamo
        fields = [
            'id', 'libro', 'libro_titulo', 'usuario', 'usuario_nombre',
            'fecha_prestamo', 'fecha_devolucion_esperada', 'fecha_devolucion_real',
            'estado', 'renovaciones', 'multa', 'notas'
        ]
        read_only_fields = ['fecha_prestamo']
