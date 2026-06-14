from django.db import connection
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
import redis

# Create your views here.
class HealthCheckView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        database_status = "disconnected"
        redis_status = "disconnected"

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            database_status = "connected"
        except Exception:
            database_status = "disconnected"

        
        try:
            redis_client = redis.from_url(settings.REDIS_URL)
            redis_client.ping()
            redis_status = "connected"
        except Exception:
            redis_status = "disconnected"

        overall_status = "ok" if database_status == "connected" and redis_status == "connected" else "error"


        return Response(
            {
                "status": overall_status,
                "service": "django-saas-backend",
                "database": database_status,
                "redis": redis_status,
            },
            status= status.HTTP_200_OK
            if overall_status == "ok" 
            else status.HTTP_500_INTERNAL_SERVER_ERROR
        )

    # This will raise the execption to the global error handler
    # def get(self, request):
    #     with connection.cursor() as cursor:
    #         cursor.execute("SELECTING 1")

    #     return Response({"status": "ok"})

        