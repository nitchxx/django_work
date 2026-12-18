from rest_framework import serializers
from students.models import note

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = note
        fields = '__all__'