from django.contrib import admin
from myapp.models import formtbl, filetbl

# Register your models here.
admin.site.register(formtbl) 
admin.site.register(filetbl)