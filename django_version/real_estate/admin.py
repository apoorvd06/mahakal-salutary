from django.contrib import admin
from .models import Property, PropertyImage, PropertyVideo


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 3


class PropertyVideoInline(admin.TabularInline):
    model = PropertyVideo
    extra = 1


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'locality',
        'price',
        'area_sqft',
        'condition',
        'status',
    )

    list_filter = (
        'category',
        'condition',
        'status',
        'locality',
    )

    search_fields = ('title', 'locality')

    inlines = [PropertyImageInline, PropertyVideoInline]


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ('property', 'caption')


@admin.register(PropertyVideo)
class PropertyVideoAdmin(admin.ModelAdmin):
    list_display = ('property', 'title', 'video_type')