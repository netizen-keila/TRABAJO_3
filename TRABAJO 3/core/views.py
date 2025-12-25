from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from .models import Preference
from .serializers import UserSerializer, PreferenceSerializer
from .services import SpotifyService

# CRUD de Usuarios
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

# Gestión de Favoritos
class PreferenceViewSet(viewsets.ModelViewSet):
    queryset = Preference.objects.all()
    serializer_class = PreferenceSerializer

# Integración Externa: Búsqueda en Spotify
class SpotifySearch(APIView):
    def get(self, request):
        query = request.query_params.get('q')
        if not query:
            return Response({"error": "Falta el parámetro de búsqueda 'q'"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            results = SpotifyService.search_spotify(query)
            return Response(results)
        except Exception as e:
            return Response({"error": "Error conectando con Spotify"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)