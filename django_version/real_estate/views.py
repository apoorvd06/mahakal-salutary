from django.shortcuts import render, get_object_or_404
from .models import Property


def property_list(request):

    properties = Property.objects.filter(status='available')

    category = request.GET.get('category', '')
    locality = request.GET.get('locality', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    if category:
        properties = properties.filter(category=category)

    if locality:
        properties = properties.filter(locality__icontains=locality)

    if min_price:
        properties = properties.filter(price__gte=min_price)

    if max_price:
        properties = properties.filter(price__lte=max_price)

    context = {
        'properties': properties,
        'categories': Property.CATEGORY_CHOICES,
        'selected_category': category,
        'selected_locality': locality,
        'min_price': min_price,
        'max_price': max_price,
    }

    return render(request, 'real_estate/property_list.html', context)


def property_detail(request, property_id):

    property = get_object_or_404(
        Property,
        id=property_id,
        status='available'
    )

    return render(
        request,
        'real_estate/property_detail.html',
        {'property': property}
    )