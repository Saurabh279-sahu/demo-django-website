from django.contrib import admin
from myapp.models import formtbl, filetbl ,signuptbl

# Register your models here.
admin.site.register(formtbl) 
admin.site.register(filetbl)
admin.site.register(signuptbl)