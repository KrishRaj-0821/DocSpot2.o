## 2024-05-24 - [Django REST Framework N+1 on Nested Serializers]
**Learning:** DRF nested serializers and SerializerMethodField that fetch related data cause massive N+1 queries if the base queryset isn't optimized. For `DoctorProfileViewSet`, not using `select_related` and `prefetch_related` created a hidden N+1 bottleneck when serializing user details and reviews.
**Action:** When working with Django REST Framework viewsets using nested serializers, explicitly use `select_related` for foreign key/one-to-one relations and `prefetch_related` for reverse/many-to-many relations in the queryset.
## 2024-05-18 - Bulk create objects
**Learning:** Creating multiple objects in a loop using `.create()` executes an N+1 query problem which severely degrades performance.
**Action:** Always prefer `Model.objects.bulk_create()` with a list comprehension for bulk inserting objects in Django.
## 2024-08-12 - N+1 Queries in DRF Nested Serializers
**Learning:** When using DRF ModelViewSets with serializers that include nested serializers (like `AppointmentSerializer` which includes `DoctorProfileSerializer` which includes `ReviewSerializer` which includes `UserSerializer`), leaving the underlying query untouched causes massive N+1 queries. Django REST framework does not auto-optimize these lookups.
**Action:** Always explicitly use `select_related` for ForeignKeys/OneToOnes and `prefetch_related` for reverse/ManyToMany relations in the viewset's `queryset` when the serializer returns related data.
