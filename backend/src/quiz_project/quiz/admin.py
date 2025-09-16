from django.contrib import admin
from .models import (
    Test, Question, AnswerOption,
    TestResult, User, UserAnswer, UserAnswerOption
)
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Дополнительная информация", {"fields": ("created_at",)}),
    )
    readonly_fields = ("created_at",)




admin.site.register(Test)
admin.site.register(Question)
admin.site.register(AnswerOption)
admin.site.register(TestResult)
admin.site.register(UserAnswer)
admin.site.register(UserAnswerOption)
