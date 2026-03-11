from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Problem, SolutionStep, AdditionalImage, FAQ


class AdditionalImageInline(admin.TabularInline):
    model = AdditionalImage
    extra = 1
    fields = ('image', 'caption', 'order')


class SolutionStepInline(admin.StackedInline):
    model = SolutionStep
    extra = 1
    fields = ('title', 'description', 'image', 'video_url', 'order')


class FAQInline(admin.TabularInline):
    model = FAQ
    extra = 1
    fields = ('question', 'answer', 'order')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'order', 'problem_count')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

    def problem_count(self, obj):
        return obj.problem_set.count()

    problem_count.short_description = 'Кількість проблем'


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'is_active', 'order', 'created_at', 'preview_image')
    list_filter = ('category', 'difficulty', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description')
    inlines = [SolutionStepInline, AdditionalImageInline, FAQInline]
    fieldsets = (
        ('Основна інформація', {
            'fields': ('category', 'title', 'slug', 'description', 'difficulty')
        }),
        ('Медіа', {
            'fields': ('icon', 'main_image')
        }),
        ('Налаштування', {
            'fields': ('is_active', 'order')
        })
    )

    def preview_image(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.main_image.url)
        return '-'

    preview_image.short_description = 'Зображення'


@admin.register(SolutionStep)
class SolutionStepAdmin(admin.ModelAdmin):
    list_display = ('title', 'problem', 'order')
    list_filter = ('problem__category',)
    search_fields = ('title', 'problem__title')
    list_editable = ('order',)


@admin.register(AdditionalImage)
class AdditionalImageAdmin(admin.ModelAdmin):
    list_display = ('caption', 'problem', 'order', 'preview_image')
    list_filter = ('problem__category',)
    search_fields = ('caption', 'problem__title')
    list_editable = ('order',)

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.image.url)
        return '-'

    preview_image.short_description = 'Превʼю'