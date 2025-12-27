from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import qrcode
from io import BytesIO
from django.core.files import File

class BusPass(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    valid_until = models.DateField(default=timezone.now)
    balance = models.FloatField(default=0)
    qr_code = models.ImageField(upload_to='qr_codes', blank=True)

    def __str__(self):
        return f"{self.user.username} Pass"

    def save(self, *args, **kwargs):
        qr_data = f"User: {self.user.username}, Valid Until: {self.valid_until}"
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(qr_data)
        qr.make(fit=True)
        img = qr.make_image(fill_color='black', back_color='white')
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        self.qr_code.save(f'{self.user.username}_qr.png', File(buffer), save=False)
        super().save(*args, **kwargs)

class Transaction(models.Model):
    bus_pass = models.ForeignKey(BusPass, on_delete=models.CASCADE)
    amount = models.FloatField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bus_pass.user.username} - {self.amount}"


class Transaction(models.Model):
    bus_pass = models.ForeignKey(BusPass, on_delete=models.CASCADE)
    amount = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.bus_pass.user.username} - ₹{self.amount}"
