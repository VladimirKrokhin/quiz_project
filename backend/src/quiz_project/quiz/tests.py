from django.test import TestCase
from .models import User, Test, Question, AnswerOption

class SimpleQuizTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create(username="alice", password_hash="x")
        self.test = Test.objects.create(author=self.user, title="Simple", description="")
        q1 = Question.objects.create(test=self.test, text="2+2?")
        AnswerOption.objects.create(question=q1, text="3", is_correct=False)
        AnswerOption.objects.create(question=q1, text="4", is_correct=True)

    def test_setup(self):
        self.assertEqual(self.test.questions.count(), 1)
        q = self.test.questions.first()
        self.assertEqual(q.answer_options.count(), 2)
