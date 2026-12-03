from rest_framework import serializers
from .models import Livro


# Converte os dados dos livros para o formato JSON
class LivroSerializer(serializers.ModelSerializer):

    class Meta:
        model = Livro
        fields = '__all__'