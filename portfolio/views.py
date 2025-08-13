from django.shortcuts import render
from .models import settings,services,Customer
# Create your views here.
def home(request):
    settingss=settings.objects.all().first()
    servicess=services.objects.all()
    customers=Customer.objects.all()
    return render(request, "portfolio/home.html",{'settings':settingss,'services':servicess,'customer':customers})
