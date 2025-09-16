from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import User, Test, Question, AnswerOption, TestResult
from .serializers import (
    TestSerializer, QuestionSerializer,
    AnswerOptionSerializer, SubmitTestSerializer, TestResultSerializer
)


class TestViewSet(viewsets.ModelViewSet):
    queryset = Test.objects.all().select_related("author")
    serializer_class = TestSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class AnswerOptionViewSet(viewsets.ModelViewSet):
    queryset = AnswerOption.objects.all()
    serializer_class = AnswerOptionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class TestResultViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TestResult.objects.all().select_related("user", "test")
    serializer_class = TestResultSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


from rest_framework.views import APIView


class SubmitTestAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def post(self, request, *args, **kwargs):
        serializer = SubmitTestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        out = TestResultSerializer(result)
        return Response(out.data, status=status.HTTP_201_CREATED)
