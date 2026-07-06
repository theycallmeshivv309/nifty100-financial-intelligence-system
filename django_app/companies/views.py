
from django.shortcuts import render, get_object_or_404
from .models import Company, ProfitLoss, HealthScore
from django.http import JsonResponse


def home(request):
    total_companies = Company.objects.count()

    context = {
        'total_companies': total_companies
    }

    return render(request, 'companies/home.html', context)


def company_list(request):
    companies = Company.objects.all().order_by('company_name')

    context = {
        'companies': companies
    }

    return render(request, 'companies/company_list.html', context)


def company_detail(request, symbol):
    company = get_object_or_404(Company, symbol=symbol)

    profits = ProfitLoss.objects.filter(symbol=symbol).order_by('year_label')

    health = HealthScore.objects.filter(symbol=symbol).first()

    context = {
        'company': company,
        'profits': profits,
        'health': health
    }

    return render(request, 'companies/company_detail.html', context)

def dashboards(request):
    return render(request, 'companies/dashboards.html')


def api_companies(request):
    companies = Company.objects.all()

    data = []

    for company in companies:
        data.append({
            "symbol": company.symbol,
            "company_name": company.company_name,
            "sector": company.sector
        })

    return JsonResponse(data, safe=False)


def api_company_detail(request, symbol):
    company = get_object_or_404(Company, symbol=symbol)

    health = HealthScore.objects.filter(symbol=symbol).first()

    data = {
        "symbol": company.symbol,
        "company_name": company.company_name,
        "sector": company.sector,
        "website": company.website,
        "health_score": health.health_score if health else None,
        "health_label": health.health_label if health else None
    }

    return JsonResponse(data)
