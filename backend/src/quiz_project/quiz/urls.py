from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TestViewSet, QuestionViewSet, AnswerOptionViewSet, TestResultViewSet, SubmitTestAPIView

router = DefaultRouter()
router.register("tests", TestViewSet, basename="test")
router.register("questions", QuestionViewSet, basename="question")
router.register("options", AnswerOptionViewSet, basename="option")
router.register("results", TestResultViewSet, basename="result")

urlpatterns = [
    path("", include(router.urls)),
    path("submit/", SubmitTestAPIView.as_view(), name="submit-test"),
]
