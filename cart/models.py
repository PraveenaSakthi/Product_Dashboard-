from django.db import models

# Create your models here.
class Cart(models.Model):
    Item_name=models.TextField(max_length=200)
    Item_img=models.ImageField(upload_to='cart/')
    Item_price=models.DecimalField(max_digits=20,decimal_places=2)

    def __str__(self):
        return super().__str__()
    

