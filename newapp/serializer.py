from rest_framework import serializers
from .models import Product



class Productserializer(serializers.ModelSerializer):
    name=serializers.CharField(max_length=100)
    price=serializers.FloatField()
    quantity=serializers.IntegerField()
    class Meta:
        model=Product
        fields=('__all__')
