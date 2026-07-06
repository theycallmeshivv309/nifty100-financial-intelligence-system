from django.db import models


class Company(models.Model):
    symbol = models.CharField(max_length=20, primary_key=True)
    company_name = models.CharField(max_length=255)
    sector = models.CharField(max_length=255, null=True)
    company_logo = models.TextField(null=True)
    website = models.TextField(null=True)
    nse_url = models.TextField(null=True)
    bse_url = models.TextField(null=True)
    face_value = models.FloatField(null=True)
    book_value = models.FloatField(null=True)

    class Meta:
        managed = False
        db_table = 'dim_company'


class ProfitLoss(models.Model):
    id = models.AutoField(primary_key=True)
    symbol = models.CharField(max_length=20)
    year_label = models.CharField(max_length=20)
    sales = models.FloatField()
    expenses = models.FloatField()
    operating_profit = models.FloatField()
    opm_pct = models.FloatField()
    net_profit = models.FloatField()
    eps = models.FloatField()

    class Meta:
        managed = False
        db_table = 'fact_profit_loss'


class HealthScore(models.Model):
    symbol = models.CharField(max_length=20, primary_key=True)
    health_score = models.FloatField()
    health_label = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'fact_ml_scores'