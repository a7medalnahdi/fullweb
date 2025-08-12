# real_estate_site/projects/admin.py

from django.contrib import admin
from .models import Project, Inquiry # <== تأكد من استيراد Inquiry هنا أيضاً

# سجل نموذج Project (كما كان سابقاً)
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'status', 'launch_date', 'created_at')
    list_filter = ('status', 'location', 'launch_date')
    search_fields = ('name', 'description', 'location')
    date_hierarchy = 'launch_date'
    # يمكنك إضافة المزيد من التخصيص هنا لاحقاً

# <== تأكد من وجود هذا الجزء بالكامل لنموذج Inquiry
@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'project', 'submitted_at') # الأعمدة الظاهرة في قائمة الاستفسارات
    list_filter = ('project', 'submitted_at') # خيارات التصفية
    search_fields = ('name', 'email', 'message') # حقول البحث
    readonly_fields = ('submitted_at',) # جعل هذا الحقل للقراءة فقط في لوحة التحكم