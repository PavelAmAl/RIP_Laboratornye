from django.shortcuts import render
from .services import SERVICES
from .calculations import CURRENT_CALCULATION

def service_list(request):
    search_query = request.GET.get('search', '')
    if search_query:
        filtered_services = [s for s in SERVICES if search_query.lower() in s['name'].lower()]
    else:
        filtered_services = SERVICES

    services_in_calculation_count = len(CURRENT_CALCULATION['selected_services_ids'])

    context = {
        'services': filtered_services,
        'calculation': CURRENT_CALCULATION,
        'services_count': services_in_calculation_count,
        'search_query': search_query,
    }
    return render(request, 'calculator/service_list.html', context)

def service_detail(request, service_id):
    service = next((s for s in SERVICES if s['id'] == service_id), None)
    if service is None:
        return service_list(request)
    context = {'service': service}
    return render(request, 'calculator/service_detail.html', context)

def calculation_detail(request):
    selected_services = [s for s in SERVICES if s['id'] in CURRENT_CALCULATION['selected_services_ids']]
    context = {
        'calculation': CURRENT_CALCULATION,
        'selected_services': selected_services,
    }
    return render(request, 'calculator/calculation_detail.html', context)