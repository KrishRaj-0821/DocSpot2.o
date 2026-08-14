## 2024-05-24 - [Django REST Framework N+1 on Nested Serializers]
**Learning:** DRF nested serializers and SerializerMethodField that fetch related data cause massive N+1 queries if the base queryset isn't optimized. For `DoctorProfileViewSet`, not using `select_related` and `prefetch_related` created a hidden N+1 bottleneck when serializing user details and reviews.
**Action:** When working with Django REST Framework viewsets using nested serializers, explicitly use `select_related` for foreign key/one-to-one relations and `prefetch_related` for reverse/many-to-many relations in the queryset.
## 2024-05-18 - Bulk create objects
**Learning:** Creating multiple objects in a loop using `.create()` executes an N+1 query problem which severely degrades performance.
**Action:** Always prefer `Model.objects.bulk_create()` with a list comprehension for bulk inserting objects in Django.
## 2024-05-25 - [Django REST Framework N+1 on SerializerMethodField for related models]
**Learning:** `SerializerMethodField` that accesses reverse foreign key models (like `hospital_departments` in `HospitalProfileSerializer`) can cause N+1 query problems. For `HospitalProfileViewSet`, not using `prefetch_related` created a hidden N+1 bottleneck when serializing facilities and departments.
**Action:** Always inspect the serializer methods when determining `prefetch_related` / `select_related` on querysets to make sure that reverse relationships are fetched eagerly, especially when serializing collections.
