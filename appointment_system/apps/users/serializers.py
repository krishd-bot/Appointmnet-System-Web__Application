from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Register

class RegisterUser(serializers.ModelSerializer):
    class Meta :
        model = User
        fields = ['username', 'password', 'email', 'phone']
        extra_kwargs = {
            'password' : {'write_only' : True}
        }

    def create()