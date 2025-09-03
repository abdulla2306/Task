from rest_framework.routers import DefaultRouter
from .views import GroupViewSet, StudentGroupViewSet

router = DefaultRouter()
router.register(r'groups', GroupViewSet)
router.register(r'student-groups', StudentGroupViewSet)

urlpatterns = router.urls
