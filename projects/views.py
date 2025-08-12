# real_estate_site/projects/views.py

from django.shortcuts import render, get_object_or_404, redirect # تأكد من وجود redirect هنا
from django.urls import reverse # لاستخدام reverse في إعادة التوجيه (أصبح غير ضروري هنا حالياً، لكن لن يضر وجوده)
from django.contrib import messages # لعرض رسائل النجاح/الخطأ
from .models import Project, Inquiry # تأكد من استيراد Inquiry

# --- دالة الـ View للصفحة الرئيسية ---
def home_page(request):
    # استرجاع عدد محدود من المشاريع (آخر 3 مشاريع مثلاً) لعرضها كمشاريع مميزة على الصفحة الرئيسية
    featured_projects = Project.objects.all().order_by('-created_at')[:3] 
    context = {
        'featured_projects': featured_projects
    }
    # هذه الدالة ستعرض القالب 'home.html'
    return render(request, 'projects/home.html', context)

# --- دالة الـ View لقائمة المشاريع (موجودة لديك مسبقاً) ---
def project_list(request):
    projects = Project.objects.all().order_by('-created_at') # استرجاع جميع المشاريع
    context = {
        'projects': projects
    }
    return render(request, 'projects/project_list.html', context)

# --- دالة الـ View لتفاصيل المشروع الواحد (موجودة لديك مسبقاً) ---
def project_detail(request, pk): # pk يمثل Primary Key (ID المشروع)
    project = get_object_or_404(Project, pk=pk)

    # معالجة حقل 'gallery_image_urls'
    gallery_images = []
    if project.gallery_image_urls:
        gallery_images = [url.strip() for url in project.gallery_image_urls.split(',') if url.strip()]

    # معالجة حقل 'features_list'
    features = []
    if project.features_list:
        features = [line.strip() for line in project.features_list.split('\n') if line.strip()]

    context = {
        'project': project,
        'gallery_images': gallery_images,
        'features': features,
    }
    return render(request, 'projects/project_detail.html', context)

# --- دالة الـ View لإرسال الاستفسارات (موجودة لديك مسبقاً) ---
def submit_inquiry(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        project_id = request.POST.get('project_id')

        project = None
        if project_id:
            try:
                project = Project.objects.get(pk=project_id)
            except Project.DoesNotExist:
                project = None 

        inquiry = Inquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message,
            project=project
        )

        messages.success(request, 'تم استلام استفسارك بنجاح! سنتواصل معك قريباً.')

        if project:
            return redirect('projects:detail', pk=project.pk)
        else:
            return redirect('home') # إعادة التوجيه إلى الصفحة الرئيسية

    messages.error(request, 'طريقة الطلب غير صحيحة. يرجى ملء النموذج بشكل صحيح.')
    return redirect('home')