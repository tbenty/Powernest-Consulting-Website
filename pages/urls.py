from django.urls import path
from . import views

urlpatterns = [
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
