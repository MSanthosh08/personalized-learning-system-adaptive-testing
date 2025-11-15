from django.contrib import admin
from .models import Question, Attempt

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('id','text','topic','difficulty','correct_option')
    list_filter = ('topic',)
    search_fields = ('text',)

@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ('id','question','user_id','is_correct','timestamp')
    list_filter = ('is_correct','user_id')
