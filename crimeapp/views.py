from django.shortcuts import render ,redirect
from .models import CrimeReport
def home(request):
    return render(request,'home.html')

def report_crime(request):
    if request.method=="POST":
        CrimeReport.objects.create(
            name=request.POST['name'],
            crime_type=request.POST['crime_type'],
            location=request.POST['location'],
            description=request.POST['description']
        )
        return redirect('home')
    return render(request,'report.html')

def track_status(request):
    reports= CrimeReport.objects.all()
    return render(request,'status.html', {'reports':reports})

# Create your views here.
