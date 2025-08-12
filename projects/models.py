# project_site/projects/models.py
# (المسار التوضيحي للملف داخل هيكل مشروع Django)

from django.db import models

class Project(models.Model):
    # معلومات أساسية عن المشروع
    name = models.CharField(max_length=200, verbose_name="اسم المشروع")
    description = models.TextField(verbose_name="وصف المشروع")
    location = models.CharField(max_length=255, verbose_name="الموقع")

    # حالة المشروع (خيارات محددة لسهولة الإدارة)
    STATUS_CHOICES = [
        ('available', 'متاح للبيع'),
        ('coming_soon', 'قريباً'),
        ('sold_out', 'تم البيع بالكامل'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='available',
        verbose_name="حالة المشروع"
    )

    # معلومات الصور والفيديوهات
    # (ملاحظة: لتبسيط البداية، سنستخدم حقل واحد للصورة الرئيسية و حقل نصي لروابط صور المعرض والفيديو)
    # في المستقبل، يمكن تطوير هذا ليكون أكثر ديناميكية باستخدام نماذج علاقات.)
    main_image = models.ImageField(upload_to='project_images/', verbose_name="الصورة الرئيسية")
    # يمكن تخزين روابط صور المعرض مفصولة بفواصل، أو كـ JSON إذا أردت المزيد من التعقيد
    gallery_image_urls = models.TextField(
        blank=True,
        null=True,
        verbose_name="روابط صور المعرض (افصل بينها بفاصلة)"
    )
    video_url = models.URLField(
        blank=True,
        null=True,
        verbose_name="رابط فيديو المشروع (YouTube/Vimeo)"
    )

    # تفاصيل الوحدة السكنية
    unit_area = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="مساحة الوحدة (مثال: 150 متر مربع)"
    )
    num_bedrooms = models.IntegerField(
        blank=True,
        null=True,
        verbose_name="عدد غرف النوم"
    )
    num_bathrooms = models.IntegerField(
        blank=True,
        null=True,
        verbose_name="عدد الحمامات"
    )
    price_range = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="نطاق السعر (مثال: تبدأ من 1,200,000 ريال)"
    )
    launch_date = models.DateField(
        blank=True,
        null=True,
        verbose_name="تاريخ الإطلاق"
    )

    # مميزات المشروع (يمكن تخزينها كنص طويل مفصول بأسطر أو فواصل)
    features_list = models.TextField(
        blank=True,
        null=True,
        verbose_name="مميزات المشروع (اكتب كل ميزة في سطر جديد)"
    )

    # رابط الخريطة
    map_link = models.URLField(
        blank=True,
        null=True,
        verbose_name="رابط موقع المشروع على الخريطة"
    )
    
    # حقول إضافية لإدارة المشروع
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخر تحديث")

    class Meta:
        verbose_name = "مشروع"
        verbose_name_plural = "المشاريع"
        ordering = ['-created_at'] # ترتيب المشاريع الأحدث أولاً

    def __str__(self):
        return self.name # كيف يظهر اسم المشروع في لوحة التحكم
    
    # real_estate_site/projects/models.py

# ... (بقية كود Project Model في الأعلى)

class Inquiry(models.Model):
    name = models.CharField(max_length=100, verbose_name="الاسم الكريم")
    email = models.EmailField(verbose_name="البريد الإلكتروني")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="رقم الهاتف")
    message = models.TextField(verbose_name="رسالة الاستفسار")

    project = models.ForeignKey(
        'Project', 
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name="المشروع المستفسر عنه"
    )

    submitted_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الاستفسار")

    class Meta:
        verbose_name = "استفسار"
        verbose_name_plural = "الاستفسارات"
        ordering = ['-submitted_at']

    def __str__(self):
        return f"استفسار من {self.name} بخصوص {self.project.name if self.project else 'مشروع عام'}"