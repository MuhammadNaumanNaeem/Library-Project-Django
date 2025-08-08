from rest_framework import serializers
from .models import Borrow
from books.models import Book
from users.models import User

class BorrowSerializer(serializers.ModelSerializer):
    # Correct: Link to book ID
    book_id = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all(), source='bookId',write_only=True
    )
    
    # Correct: Show username
    username = serializers.CharField(source='userId.username', read_only=True)
    
    # Correct: CustomUser ID
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='userId',write_only=True
    )

    # Correct: Nested book attributes
    book_name = serializers.CharField(source='bookId.book_name', read_only=True)
    author_name = serializers.CharField(source='bookId.author_name', read_only=True)
    price = serializers.SerializerMethodField()

    class Meta:
        model = Borrow
        fields = [
            'id', 'user_id', 'username', 'book_id', 'book_name',
            'author_name', 'price', 'stock','issue_date', 'return_date'
        ]

    def get_price(self,obj):
        return obj.stock * obj.bookId.book_price
