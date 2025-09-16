from rest_framework import serializers
from .models import (
    User, Test, Question, AnswerOption,
    TestResult, UserAnswer, UserAnswerOption
)


class UserSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ("id", "username", "created_at", "roles")
        read_only_fields = ("created_at",)

    def get_roles(self, obj):
        return [ur.role.name for ur in obj.user_roles.select_related("role").all()]


class AnswerOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnswerOption
        fields = ("id", "text", "is_correct")


class QuestionSerializer(serializers.ModelSerializer):
    answer_options = AnswerOptionSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ("id", "text", "answer_options")


class TestSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)
    author = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Test
        fields = ("id", "title", "description", "author", "created_at", "questions")
        read_only_fields = ("created_at", "author")


class UserAnswerOptionCreateSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    chosen_option_ids = serializers.ListField(
        child=serializers.IntegerField(), allow_empty=False
    )


class SubmitTestSerializer(serializers.Serializer):
    test_id = serializers.IntegerField()
    user_id = serializers.IntegerField()
    answers = UserAnswerOptionCreateSerializer(many=True)

    def validate(self, data):
        try:
            test = Test.objects.get(pk=data["test_id"])
        except Test.DoesNotExist:
            raise serializers.ValidationError("Test not found.")
        try:
            user = User.objects.get(pk=data["user_id"])
        except User.DoesNotExist:
            raise serializers.ValidationError("User not found.")
        data["test_obj"] = test
        data["user_obj"] = user
        return data

    def create(self, validated_data):
        test = validated_data["test_obj"]
        user = validated_data["user_obj"]
        answers = validated_data["answers"]

        total_questions = test.questions.count()
        correct_count = 0

        result = TestResult.objects.create(user=user, test=test, score=0)

        for item in answers:
            q_id = item["question_id"]
            chosen_ids = set(item["chosen_option_ids"])
            try:
                question = test.questions.get(pk=q_id)
            except Question.DoesNotExist:
                # Пропускаем ответы к несуществующим/чужим вопросам
                continue

            # создаём UserAnswer
            ua = UserAnswer.objects.create(result=result, question=question)

            # сохраняем выбранные опции
            for opt_id in chosen_ids:
                try:
                    option = question.answer_options.get(pk=opt_id)
                    UserAnswerOption.objects.create(user_answer=ua, answer_option=option)
                except AnswerOption.DoesNotExist:
                    # пропускаем неверные опции
                    continue

            # Подсчёт правильности
            correct_option_ids = set(
                question.answer_options.filter(is_correct=True).values_list("id", flat=True)
            )
            if chosen_ids == correct_option_ids:
                correct_count += 1

        # вычисляем балл (количество правильных ответов)
        result.score = correct_count
        result.save()
        return result


class TestResultSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")
    test = serializers.ReadOnlyField(source="test.title")

    class Meta:
        model = TestResult
        fields = ("id", "user", "test", "score", "completed_at")
