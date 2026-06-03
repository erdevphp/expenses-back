from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Message
from .serializers import MessageSerializer


class MessageListCreate(ListCreateAPIView):
    queryset = Message.objects.all().order_by('-date')
    serializer_class = MessageSerializer


class MessageDetails(RetrieveUpdateDestroyAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer