from django.contrib import admin
from .models import Category, Question, Comment

# Register your models here.

# Register Category
admin.site.register(Category)

# Register Question with approve option
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'approved', 'created_at')
    list_filter = ('approved', 'category')
    actions = ['approve_questions']

    def approve_questions(self, request, queryset):
        queryset.update(approved=True)

# Register Comment
admin.site.register(Comment)