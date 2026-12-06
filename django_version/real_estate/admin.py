from django.contrib import admin
from .models import Property, PropertyImage


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 3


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

    inlines = [PropertyImageInline]


admin.site.register(PropertyImage)