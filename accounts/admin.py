from django.contrib import admin
from accounts.models import CustomUser,Student  # Import your custom user model
# Register your models here.
admin.site.register(CustomUser)  # Assuming you have a CustomUser model defined in models.py
admin.site.register(Student)  # Register the Student model if you have it defined in models.py