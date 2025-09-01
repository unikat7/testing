
from rest_framework import serializers
from .models import ExpenseIncome
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

class ExpenseIncomeSerializer(serializers.ModelSerializer):
    total=serializers.IntegerField(read_only=True)
    class Meta:
        model=ExpenseIncome
        fields=['id','user','title','description','amount','transaction_type','tax','tax_type','total','created_at','updated_at']
        read_only_fields=['id','total','created_at','updated_at']


class UserRegisterSerializer(serializers.ModelSerializer):
    confirm_password=serializers.CharField(write_only=True)
    password=serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=['id','username','password','confirm_password']
        read_only_fields=['id']

    def validate(self,data):
        if data['password']!=data['confirm_password']:
            raise serializers.ValidationError("password doesnot match!!!!")
        return data
    
    def create(self,validated_data):
        validated_data.pop('confirm_password')
        validated_data['password'] = make_password(validated_data['password'])  
        return User.objects.create_user(**validated_data)

