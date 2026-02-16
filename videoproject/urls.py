from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from videos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('upload/', views.upload_video, name='upload_video'),
    path('delete/<int:id>/', views.delete_video, name='delete_video'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
