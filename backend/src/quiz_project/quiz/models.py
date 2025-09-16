from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.utils import timezone


class User(AbstractUser):
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
class Test(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="authored_tests"
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title


class Question(models.Model):
    id = models.BigAutoField(primary_key=True)
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField()

    def __str__(self):
        return f"Q{self.id} ({self.test.title})"


class AnswerOption(models.Model):
    id = models.BigAutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answer_options")
    text = models.TextField()
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"Option {self.id} for Q{self.question.id}"



class TestResult(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="test_results"
    )
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name="results")
    score = models.IntegerField()
    completed_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user} - {self.test} ({self.score})"

class UserAnswer(models.Model):
    id = models.BigAutoField(primary_key=True)
    result = models.ForeignKey(TestResult, on_delete=models.CASCADE, related_name="user_answers")
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="user_answers")

    def __str__(self):
        return f"Answer by {self.result.user} for Q{self.question.id}"


class UserAnswerOption(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_answer = models.ForeignKey(UserAnswer, on_delete=models.CASCADE, related_name="chosen_options")
    answer_option = models.ForeignKey(AnswerOption, on_delete=models.CASCADE)

    def __str__(self):
        return f"Chosen option {self.answer_option.id}"