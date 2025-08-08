from rest_framework import serializers
from .models import Book,Author

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model=Author
        fields= ['id','author_name']

class BookSerializer(serializers.ModelSerializer):
    #Write only: accept author ID to assign to book_author FK
    author_id = serializers.PrimaryKeyRelatedField(
         queryset=Author.objects.all(), source='book_author', write_only=True
      )
    # Read only: return author name on GET
    author_name = serializers.CharField(source='book_author.author_name', read_only=True)

    class Meta:
        model = Book
        fields = [
            'id','book_name', 'author_id', 'author_name',
            'book_price', 'book_total_stock', 'book_available_stock'
        ]