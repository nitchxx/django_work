
from rest_framework import serializers
from django.contrib.auth.hashers import make_password, check_password
from .models import Register


# SIGNUP SERIALIZER
class SignupSerializer(serializers.ModelSerializer):

    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = Register
        fields = ['name', 'password', 'confirm_password']

    def validate(self, data):

        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'Passwords do not match'
            })

        return data

    def create(self, validated_data):

        validated_data.pop('confirm_password')

        validated_data['password'] = make_password(
            validated_data['password']
        )

        return Register.objects.create(**validated_data)


# LOGIN SERIALIZER
class LoginSerializer(serializers.Serializer):

    name = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):

        try:
            user = Register.objects.get(name=data['name'])
        except Register.DoesNotExist:
            raise serializers.ValidationError("Invalid credentials")

        if not check_password(data['password'], user.password):
            raise serializers.ValidationError("Invalid credentials")

        data['user'] = user

        return data
