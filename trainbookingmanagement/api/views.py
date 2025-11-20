from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from booking.models import Passenger
from rest_framework.decorators import api_view
from .serializers import PassengerSerializers
from rest_framework.response import Response
from rest_framework.views import APIView

# Create your views here.

@api_view(['GET','POST','PUT'])
def passengerhome(request,):
    if request.method=='GET':
        passenger_details = Passenger.objects.all()
        serializer = PassengerSerializers(passenger_details,many=True)
        return Response(serializer.data)

    elif request.method =='POST':
        serializer = PassengerSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"booking successfull",'data':serializer.data})
        return Response({"message":serializer.errors})
    
@api_view(['GET','PUT','PATCH','DELETE'])
def DetailView(request,pk):
    passenger_details = get_object_or_404(Passenger,pk=pk)

    if request.method == 'GET':
        serializer = PassengerSerializers(passenger_details)
        return Response(
            {
                "message":"details fetched successfully",
                'data':serializer.data
            }
        )
    elif request.method == "PUT":
        serializer = PassengerSerializers(passenger_details,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message":"details updated successfully",
                    'data':serializer.data
                }
            )


    elif request.method == "PATCH":
        serializer = PassengerSerializers(passenger_details,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message":"patch details updated successfully",
                    'data':serializer.data
                }
            )
        
    elif request.method == 'DELETE':
        passenger_details.delete()
        return Response(
            {
                "message":"deleted successfully"
            }
        )






class PassengerApiView(APIView):
    def get(self,request):
        passenger_details = Passenger.objects.all()
        serializer = PassengerSerializers(passenger_details,many=True)
        return Response(serializer.data)
    def post(self,request):
        serializer = PassengerSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"booking successfull",'data':serializer.data})
        return Response({"message":serializer.errors})
class PassengerDetailApiView(APIView):
    
    def get(self,request,pk):
        passenger_details = get_object_or_404(Passenger,pk=pk)
        serializer = PassengerSerializers(passenger_details)
        return Response(
            {
                "message":"detail fetched successfully",
                "data":serializer.data
            }
        )
    def put(self,request,pk):
        passenger_details = get_object_or_404(Passenger,pk=pk)
        serializer = PassengerSerializers(passenger_details,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message":"updated successfully",
                    "data":serializer.data
                }
            )
    def delete(self,request,pk):
        passenger_details = get_object_or_404(Passenger,pk=pk)
        passenger_details.delete()
        return Response(
            {
                "message":"deleted successfully"
            }
        )







