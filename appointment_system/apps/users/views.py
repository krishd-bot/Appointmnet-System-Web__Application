from rest_framework.views import APIView
from django.contrib.auth.models import User
from apps.users.serializers import RegisterSerializer
from rest_framework.response import Response

class RegisterView(APIView):

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "User Registered Successfully!!"})
        return Response(serializer.errors)