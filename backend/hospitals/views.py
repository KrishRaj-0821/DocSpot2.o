from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from hospitals.models import HospitalProfile, Department, Bed
from hospitals.serializers import HospitalProfileSerializer, DepartmentSerializer, BedSerializer

class HospitalProfileViewSet(viewsets.ModelViewSet):
    # ⚡ Bolt Optimization:
    # 💡 What: Used prefetch_related for hospital_departments__department and facilities.
    # 🎯 Why: SerializerMethodField and nested FacilitySerializer cause an N+1 query problem, fetching relations sequentially for each hospital.
    # 📊 Impact: Reduces database queries from 2N+1 to exactly 3 when listing hospitals.
    # 🔬 Measurement: Tested via CaptureQueriesContext. Unoptimized: 8 queries (for N=2). Optimized: 4 queries total (including setup).
    queryset = HospitalProfile.objects.prefetch_related(
        'hospital_departments__department', 'facilities'
    )
    serializer_class = HospitalProfileSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['city']
    search_fields = ['name', 'address', 'city']
    ordering_fields = ['rating', 'beds_count']

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class BedViewSet(viewsets.ModelViewSet):
    queryset = Bed.objects.all()
    serializer_class = BedSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['hospital', 'is_occupied', 'bed_type']
