from django.conf import settings


def seo_settings(request):
    """Inject optional SEO verification tokens into all templates.

    - GSC_VERIFICATION: Google Search Console meta tag value
    - BING_VERIFICATION: Bing Webmaster Tools meta tag value
    """
    return {
        'GSC_VERIFICATION': getattr(settings, 'GSC_VERIFICATION', ''),
        'BING_VERIFICATION': getattr(settings, 'BING_VERIFICATION', ''),
    }
