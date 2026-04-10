from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from products.lang_views import switch_language

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('lang/<str:lang>/', switch_language, name='switch_language'),
    path('', include('products.urls')),
    path('cart/', include('cart.urls')),
    path('accounts/', include('accounts.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
