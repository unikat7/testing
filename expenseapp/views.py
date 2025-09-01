from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ExpenseIncome
from .serializers import ExpenseIncomeSerializer,UserRegisterSerializer
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from django.http import Http404
from .permissions import AdminOnlyWrite,UsernamePermission
# Create your views here.
class ExpenseIncomeView(APIView):
    # authentication_classes=[SessionAuthentication]
    # permission_classes=[IsAuthenticated,AdminOnlyWrite]
    # permission_classes=[IsAuthenticated,UsernamePermission]
    def get(self,request):
        data=ExpenseIncome.objects.all()
        serializer_data=ExpenseIncomeSerializer(data,many=True)
        return Response(serializer_data.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer=ExpenseIncomeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



class UserRegisterView(APIView):
    def post(self,request):
        serializer=UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    


