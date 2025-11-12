from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from apps.addres.models import Region, District, Quarter, Address
from .serializers import RegionSerializer, DistrictSerializer, QuarterSerializer, AddressSerializer


class RegionListView(generics.ListAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer


class DistrictListView(APIView):
    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                'region_id', openapi.IN_QUERY,
                description="Viloyat ID orqali tumanlarni olish",
                type=openapi.TYPE_INTEGER,
                required=True,
                example=1
            )
        ],
        operation_description="Tanlangan viloyatga tegishli tumanlarni qaytaradi"
    )
    def get(self, request, *args, **kwargs):
        region_id = request.query_params.get('region_id')
        if not region_id:
            return Response({'error': 'region_id parameter is required'}, status=status.HTTP_400_BAD_REQUEST)

        districts = District.objects.filter(region_id=region_id)
        serializer = DistrictSerializer(districts, many=True)
        return Response(serializer.data)


class QuarterListView(APIView):
    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                'district_id', openapi.IN_QUERY,
                description="Tuman ID orqali mahallalarni olish",
                type=openapi.TYPE_INTEGER,
                required=True,
                example=10
            )
        ],
        operation_description="Tanlangan tumanga tegishli mahalla ro‘yxatini qaytaradi"
    )
    def get(self, request, *args, **kwargs):
        district_id = request.query_params.get('district_id')
        if not district_id:
            return Response({'error': 'district_id parameter is required'}, status=status.HTTP_400_BAD_REQUEST)

        quarters = Quarter.objects.filter(district_id=district_id)
        serializer = QuarterSerializer(quarters, many=True)
        return Response(serializer.data)


class AddressCreateView(generics.CreateAPIView):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer

    @swagger_auto_schema(
        operation_description="Yangi manzil (Address) yaratish",
        request_body=AddressSerializer,
        responses={201: AddressSerializer()}
    )
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
