from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import Borrow
from books.models import Book
from users.models import User
from .serializers import BorrowSerializer
from rest_framework.permissions import IsAuthenticated


# Create your views here.
@api_view (['POST','GET'])    #add book / view all
@permission_classes([IsAuthenticated])
def borrow_book(request):
    if request.method=='GET':
        borrow=Borrow.objects.all()
        serializer=BorrowSerializer(borrow, many=True)
        return Response(serializer.data)
    
    if request.method=='POST':
        serializer=BorrowSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view (['DELETE'])    #retun book 
@permission_classes([IsAuthenticated])
def return_book(request,id):
    borrow = Borrow.objects.get(id=id)
    borrow.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
