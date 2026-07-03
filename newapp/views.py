from django.shortcuts import render
from .models import Product
from .serializer import Productserializer
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.




class Employeeview(APIView):
    def post(self,request):
        data=request.data
        serializer=Productserializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status":'success','data':serializer.data})
        else:
            return Response({'status':'failed','data':'error'})
    def get(self,request,id=None):
        if id:
            data=Product.objects.get(id=id)
            serializer=Productserializer(data)
            return Response({'status':'success','data':serializer.data})
        else:
            data=Product.objects.all()
            serializer=Productserializer(data,many=True)
            return Response({'status':'success','data':serializer.data})
        
    def patch(self,request,id=None):
        item=Product.objects.get(id=id)
        data=request.data
        serializer=Productserializer(item,data=data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'data':serializer.data})
        else:
            return Response({'data':'error'})
        
    def delete(self,request,id=None):
        Product.objects.get(id=id).delete()
        return Response({'status':'success','data':'deleted'})