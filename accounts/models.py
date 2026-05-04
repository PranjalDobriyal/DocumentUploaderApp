from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# Create your models here.

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)  # make email unique
    city = models.CharField(max_length=50, blank=True, null=True)

    USERNAME_FIELD = 'email'           # use email to login
    REQUIRED_FIELDS = ['username']     # still needed for createsuperuser

    def __str__(self):
        return self.email


class UserDocument(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    document = models.FileField(upload_to='user_docs', max_length=100)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s document"

    



