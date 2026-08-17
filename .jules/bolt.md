## 2024-05-24 - [Django REST Framework N+1 on Nested Serializers]
**Learning:** DRF nested serializers and SerializerMethodField that fetch related data cause massive N+1 queries if the base queryset isn't optimized. For `DoctorProfileViewSet`, not using `select_related` and `prefetch_related` created a hidden N+1 bottleneck when serializing user details and reviews.
**Action:** When working with Django REST Framework viewsets using nested serializers, explicitly use `select_related` for foreign key/one-to-one relations and `prefetch_related` for reverse/many-to-many relations in the queryset.
## 2024-05-18 - Bulk create objects
**Learning:** Creating multiple objects in a loop using `.create()` executes an N+1 query problem which severely degrades performance.
**Action:** Always prefer `Model.objects.bulk_create()` with a list comprehension for bulk inserting objects in Django.

## 2024-11-20 - [N+1 queries with deep DRF serialization]
**Learning:** In Django Rest Framework, when a deeply nested serializer explicitly requests fields across multiple foreign keys and `prefetch_related` is NOT configured correctly at the `ViewSet` query, it creates heavy N+1 queries. Specifically, using `prefetch_related` for nested foreign keys requires specifying the full path (e.g., `doctor__hospital`) to prevent fetching objects individually when serializing related data.
**Action:** When working with nested serializers (like `AppointmentSerializer` which brings in `DoctorProfileSerializer` which in turn queries `Hospital` and `User`), prefetch the exact paths explicitly (`doctor__hospital`, `doctor__reviews`) to eliminate hundreds of queries on list endpoints. Always use `CaptureQueriesContext` to verify the actual query count drop before and after optimization.
