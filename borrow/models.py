from django.db import models
from books.models import Book
from users.models import User
# Create your models here.
class Borrow(models.Model):
    bookId=models.ForeignKey(Book, on_delete=models.CASCADE)
    userId=models.ForeignKey(User, on_delete=models.CASCADE)
    stock=models.IntegerField()
    issue_date=models.DateField()
    return_date=models.DateField()
