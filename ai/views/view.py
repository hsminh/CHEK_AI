from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class MysticWebhookView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        payload = request.data

        task_id = payload.get("task_id")
        task_status = payload.get("status")
        images = payload.get("generated", [])

        print("📩 Mystic Webhook received")
        print("Task ID:", task_id)
        print("Status:", task_status)
        print("Images:", images)

        # TODO: lưu DB nếu muốn

        return Response({"ok": True}, status=status.HTTP_200_OK)
