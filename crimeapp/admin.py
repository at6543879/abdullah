from django.contrib import admin
from .models import CrimeReport

admin.site.register(CrimeReport)
class CrimeReportAdmin(admin.ModelAdmin):
    list_display = ('name', 'crime_type', 'location', 'status')
    list_filter = ('status', 'crime_type')
    search_fields = ('name', 'location')

# Register your models here.
