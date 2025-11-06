from django.urls import path, re_path
from django.conf import settings
from . import views

urlpatterns = [
    # SEO files
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),

    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('services/compare/', views.services_compare, name='services_compare'),
    path('services/flight/', views.services_package_flight,
         name='services_package_flight'),
    path('services/soar/', views.services_package_soar,
         name='services_package_soar'),
    path('services/ultimate/', views.services_package_ultimate,
         name='services_package_ultimate'),
    path('services/infinity/', views.services_package_infinity,
         name='services_package_infinity'),
    path('services/transfers/', views.services_transfer_packages,
         name='services_transfer_packages'),
    path('reviews/', views.reviews, name='reviews'),
    path('colleges-visited/', views.colleges_visited, name='colleges_visited'),
    path('contact/', views.contact, name='contact'),
]

# Optional IndexNow key file at the site root: /<key>.txt
if getattr(settings, 'INDEXNOW_KEY', ''):
    urlpatterns.insert(0, re_path(
        rf'^{settings.INDEXNOW_KEY}\.txt$', views.indexnow_key, name='indexnow_key'))
