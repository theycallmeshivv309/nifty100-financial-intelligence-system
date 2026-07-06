from django.urls import path
from . import views



urlpatterns = [
    path('', views.home, name='home'),
    path('companies/', views.company_list, name='company_list'),
    path('company/<str:symbol>/', views.company_detail, name='company_detail'),
    path('dashboards/', views.dashboards, name='dashboards'),

    # API URLs
    path('api/companies/', views.api_companies, name='api_companies'),
    path('api/company/<str:symbol>/', views.api_company_detail, name='api_company_detail'),
]

