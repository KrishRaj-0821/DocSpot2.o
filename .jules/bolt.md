## 2024-05-24 - [Django REST Framework N+1 on Nested Serializers]
**Learning:** DRF nested serializers and SerializerMethodField that fetch related data cause massive N+1 queries if the base queryset isn't optimized. For `DoctorProfileViewSet`, not using `select_related` and `prefetch_related` created a hidden N+1 bottleneck when serializing user details and reviews.
**Action:** When working with Django REST Framework viewsets using nested serializers, explicitly use `select_related` for foreign key/one-to-one relations and `prefetch_related` for reverse/many-to-many relations in the queryset.
## 2024-05-18 - Bulk create objects
**Learning:** Creating multiple objects in a loop using `.create()` executes an N+1 query problem which severely degrades performance.
**Action:** Always prefer `Model.objects.bulk_create()` with a list comprehension for bulk inserting objects in Django.
## 2024-11-20 - [Django REST Framework N+1 on Hospital Profile]
**Learning:** For `HospitalProfileViewSet`, `HospitalProfileSerializer` was causing massive N+1 queries when accessing nested departments (`SerializerMethodField`) and facilities due to missing query optimization on the ViewSet.
**Action:** When returning resources with nested arrays of items in DRF, prefetch those related resources in the ViewSet `queryset` (e.g. `HospitalProfile.objects.prefetch_related('facilities', 'hospital_departments__department')`).
