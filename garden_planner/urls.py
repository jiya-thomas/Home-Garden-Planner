from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from gardens import views as garden_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', garden_views.dashboard, name='root_dashboard'),
    path('accounts/', include('accounts.urls')),
    path('plants/', include('plants.urls')),
    path('gardens/', include('gardens.urls')),
    path('schedules/', include('schedules.urls')),
    path('tasks/', include('tasks.urls')),
    path('journal/', include('journal.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
