from django.contrib import admin
from .models import CustomUser,UserDocument

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(UserDocument)