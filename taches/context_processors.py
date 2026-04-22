from django.conf import settings


def site_brand(request):
    return {
        "SITE_BRAND": getattr(settings, "SITE_BRAND", "Mon Agenda"),
    }
