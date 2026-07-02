from rest_framework.routers import DefaultRouter

from .api_views import (
    StatusViewSet, TypeViewSet, CategoryViewSet, SubcategoryViewSet, TransactionViewSet,
)

router = DefaultRouter()
router.register('statuses', StatusViewSet, basename='status')
router.register('types', TypeViewSet, basename='type')
router.register('categories', CategoryViewSet, basename='category')
router.register('subcategories', SubcategoryViewSet, basename='subcategory')
router.register('transactions', TransactionViewSet, basename='transaction')

urlpatterns = router.urls
