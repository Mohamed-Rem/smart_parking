# Ce fichier pour l’authentification API (token / JWT)
# Utilisée par l'ESP32 et les requêtes REST
# il sert à la communication sécurisée entre Django et ton ESP32.


from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken

# =============================
#   Login API (JWT)
# =============================
class LoginView(TokenObtainPairView):
    """
    Endpoint: /api/login/
    Permet de générer un token d’accès (JWT)
    """
    pass  # SimpleJWT gère automatiquement


# =============================
#   Refresh Token
# =============================
class RefreshTokenView(TokenRefreshView):
    """
    Endpoint: /api/token/refresh/
    """
    pass


# =============================
#   Register (Création utilisateur)
# =============================
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Endpoint: /api/register/
    Exemple de body:
    {
        "username": "amine",
        "email": "amine@example.com",
        "password": "123456"
    }
    """
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')

    if not username or not password:
        return Response({'error': 'Champs manquants'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Utilisateur déjà existant'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, email=email, password=password)
    refresh = RefreshToken.for_user(user)

    return Response({
        'message': 'Utilisateur créé avec succès',
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }, status=status.HTTP_201_CREATED)
