from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Event, EventRegistration


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'date_joined']


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'

class EventRegistrationReadSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    event = EventSerializer()
    class Meta:
        model = EventRegistration
        fields = ['id', 'user', 'event', 'registered_at']


class EventRegistrationWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventRegistration
        fields = ['id', 'user', 'event', 'registered_at']

    def validate(self, attrs):
        user = attrs.get('user')
        event = attrs.get('event')

        if EventRegistration.objects.filter(user=user, event=event).exists():
            raise serializers.ValidationError("This user is already registered for this event.")

        return attrs