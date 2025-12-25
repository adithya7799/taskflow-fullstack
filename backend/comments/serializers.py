from rest_framework import serializers
from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    user_email = serializers.ReadOnlyField(source='user.email')

    class Meta:
        model = Comment
        fields = [
            'id',
            'task',
            'user',
            'user_email',
            'content',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['user', 'task', 'created_at', 'updated_at']
