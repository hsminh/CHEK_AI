from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ai.serializers.image_search_serializer import ImageSearchSerializer
from ai.services.generated_image_services import OpenAIImageAgentService


class ImageAgentAPIView(APIView):

    def get(self, request, vendor_provider=None):
        """
        Search images based on query parameters
        """
        serializer = ImageSearchSerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)

        search_params = serializer.validated_data
        
        search_term = search_params.get('term')

        if not search_term:
            return Response(
                {"detail": "'term' parameter is required for search"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            agent_service = OpenAIImageAgentService(vendor_provider)
            
            # Extract and validate parameters
            page = search_params.get('page', 1)
            limit = search_params.get('limit', 20)
            order = search_params.get('order', 'relevance')
            filters = search_params.get('filters')

            # Call search method with validated parameters
            result = agent_service.search_images(
                query=search_term,
                page=page,
                limit=limit,
                order=order,
                filters=filters
            )

        except ValueError as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except Exception as e:
            return Response(
                {"detail": f"Search failed: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        return Response(result, status=status.HTTP_200_OK)

    def post(self, request, vendor_provider=None):
        prompt = request.data.get("prompt")
        if not prompt:
            return Response(
                {"detail": "prompt is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            agent_service = OpenAIImageAgentService(vendor_provider)
            result = agent_service.generate_image(prompt)
        except Exception as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
        data = result.get("data", {})
        return Response(
            {
                "task_id": data.get("task_id"),
                "status": data.get("status"),
            },
            status=status.HTTP_201_CREATED,
        )
