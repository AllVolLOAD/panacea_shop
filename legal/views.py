from django.shortcuts import render


def privacy_policy_view(request):
    """Политика конфиденциальности"""
    return render(request, 'legal/privacy.html')


def terms_of_service_view(request):
    """Пользовательское соглашение/оферта"""
    return render(request, 'legal/terms.html')
