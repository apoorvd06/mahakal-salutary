from django.shortcuts import render
from .models import Property


def property_list(request):

    properties = Property.objects.filter(status='available')

    category = request.GET.get('category')
    locality = request.GET.get('locality')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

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
        'selected_category': category,
        'selected_locality': locality,
        'min_price': min_price,
        'max_price': max_price,
    }

    return render(request, 'real_estate/property_list.html', context)