from rest_framework import serializers


class ImageSearchSerializer(serializers.Serializer):
    page = serializers.IntegerField(min_value=1, max_value=100, default=1)
    limit = serializers.IntegerField(min_value=1, default=20)

    order = serializers.ChoiceField(
        choices=["relevance", "recent"],
        default="relevance"
    )

    term = serializers.CharField(required=False, allow_blank=True)

    filters = serializers.JSONField(required=False)
