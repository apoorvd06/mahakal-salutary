from django.db import models


class Property(models.Model):

    CATEGORY_CHOICES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
        ('plot', 'Plots / Land'),
    ]

    CONDITION_CHOICES = [
        ('new', 'New'),
        ('old', 'Old'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    locality = models.CharField(max_length=100)

    area_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=14, decimal_places=2)

    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES)
    description = models.TextField()

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='available'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class PropertyImage(models.Model):

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='property_images/')
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Image - {self.property.title}"


class PropertyVideo(models.Model):

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='videos'
    )

    VIDEO_TYPE_CHOICES = [
        ('youtube', 'YouTube'),
        ('upload', 'Uploaded Video'),
    ]

    video_type = models.CharField(
        max_length=10,
        choices=VIDEO_TYPE_CHOICES,
        default='youtube'
    )

    video_url = models.URLField(
        blank=True,
        help_text="Paste the YouTube video URL."
    )

    video_file = models.FileField(
        upload_to='property_videos/',
        blank=True,
        null=True
    )

    title = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Video - {self.property.title}"