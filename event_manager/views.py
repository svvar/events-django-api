from rest_framework import generics, viewsets, filters
from django.contrib.auth.models import User
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response

from .models import Event, EventRegistration
from .serializers import RegisterSerializer, EventSerializer, EventRegistrationReadSerializer, EventRegistrationWriteSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    http_method_names = ['get', 'post', 'patch', 'delete']

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['date', 'location', 'organizer']
    search_fields = ['title', 'description', 'location', 'organizer']
    ordering_fields = ['date', 'created_at']


class EventRegistrationViewSet(viewsets.ModelViewSet):
    queryset = EventRegistration.objects.select_related('user', 'event').all()
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'delete']

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['user', 'event']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return EventRegistrationReadSerializer
        return EventRegistrationWriteSerializer
