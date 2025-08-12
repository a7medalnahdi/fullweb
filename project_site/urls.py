# real_estate_site/project_site/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
# from django.views.generic.base import RedirectView # <== لم نعد نحتاجها، يمكن حذفها

from projects import views as projects_views # <== تأكد من استيراد views الخاص بتطبيق projects

urlpatterns = [
    path('admin/', admin.site.urls),
    path('projects/', include('projects.urls')),
    path('', projects_views.home_page, name='home'), # <== هذا السطر يربط العنوان الرئيسي بالصفحة الرئيسية الجديدة
]

# خدمة ملفات الميديا (الصور المرفوعة) خلال التطوير
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)