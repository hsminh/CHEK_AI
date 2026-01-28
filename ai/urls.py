from django.urls import path

from ai.views.image_agent_api_view import ImageAgentAPIView

urlpatterns = [
    path("mystic/generate/<str:vendor_provider>", ImageAgentAPIView.as_view(), name="mystic-generate"),
    path("mystic/generate/", ImageAgentAPIView.as_view(), name="mystic-generate"),
]
