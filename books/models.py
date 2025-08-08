from django.db import models
# Create your models here.
class Author(models.Model):
    author_name = models.CharField(max_length=100 )

class Book(models.Model):
    book_name = models.CharField(max_length=100) 
    book_author=models.ForeignKey(Author, on_delete=models.CASCADE) #foreign key
    book_price = models.DecimalField(max_digits=8, decimal_places=2)
    book_total_stock=models.PositiveIntegerField()
    book_available_stock=models.PositiveIntegerField()


