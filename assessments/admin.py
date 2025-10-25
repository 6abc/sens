from django.contrib import admin
from .models import SensoryProfileSubmission, SensoryResponse


class SensoryResponseInline(admin.TabularInline):
    model = SensoryResponse
    extra = 0
    readonly_fields = ['category', 'question_number', 'question_text', 'response']
    can_delete = False


@admin.register(SensoryProfileSubmission)
class SensoryProfileSubmissionAdmin(admin.ModelAdmin):
    list_display = ['child_name', 'user', 'child_age', 'submission_date']
    list_filter = ['submission_date', 'user']
    search_fields = ['child_name', 'user__username']
    readonly_fields = ['submission_date']
    inlines = [SensoryResponseInline]
    
    def has_add_permission(self, request):
        return False


@admin.register(SensoryResponse)
class SensoryResponseAdmin(admin.ModelAdmin):
    list_display = ['submission', 'category', 'question_number', 'response']
    list_filter = ['category', 'response']
    search_fields = ['question_text', 'submission__child_name']
    
    def has_add_permission(self, request):
        return False
