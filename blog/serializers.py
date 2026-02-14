from .models import blog,comments
from rest_framework import serializers

class commentsserializer(serializers.ModelSerializer):
    class Meta:
        model=comments
        fields="__all__"

class blogserializer(serializers.ModelSerializer):
    comments=commentsserializer(read_only=True, many=True)
    class Meta:
        model=blog
        fields="__all__"
