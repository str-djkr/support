from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Category, Problem


class CategoryListView(ListView):
    model = Category
    template_name = 'support/category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        # Тільки категорії з активними проблемами
        return Category.objects.filter(
            problem__is_active=True
        ).distinct().order_by('order', 'name')


class ProblemListView(ListView):
    model = Problem
    template_name = 'support/problem_list.html'
    context_object_name = 'problems'
    paginate_by = 12

    def get_queryset(self):
        queryset = Problem.objects.filter(is_active=True).order_by('order', 'created_at')

        # Фільтрація за категорією
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            category = get_object_or_404(Category, slug=category_slug)
            queryset = queryset.filter(category=category)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category_slug = self.kwargs.get('category_slug')

        if category_slug:
            context['current_category'] = get_object_or_404(Category, slug=category_slug)

        # Всі категорії для фільтра
        context['all_categories'] = Category.objects.all()
        return context


class ProblemDetailView(DetailView):
    model = Problem
    template_name = 'support/problem_detail.html'
    context_object_name = 'problem'
    slug_url_kwarg = 'problem_slug'

    def get_queryset(self):
        return Problem.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        problem = self.object

        # Отримуємо пов'язані дані
        context['steps'] = problem.steps.all().order_by('order')
        context['additional_images'] = problem.additional_images.all().order_by('order')
        context['faqs'] = problem.faqs.all().order_by('order')

        # Схожі проблеми
        context['related_problems'] = Problem.objects.filter(
            category=problem.category,
            is_active=True
        ).exclude(id=problem.id).order_by('order')[:5]

        return context


def search_problems(request):
    query = request.GET.get('q', '').strip()
    problems = []

    if query:
        problems = Problem.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(steps__title__icontains=query) |
            Q(steps__description__icontains=query),
            is_active=True
        ).distinct().order_by('order', 'created_at')

    context = {
        'problems': problems,
        'query': query,
        'results_count': problems.count()
    }
    import os
    from pathlib import Path

    current_dir = os.getcwd()
    print(f"📁 Поточна папка: {current_dir}")

    # Батьківська папка
    parent_dir = Path(current_dir).parent
    print(f"📂 Батьківська папка: {parent_dir}")

    # Вміст поточної папки
    print("\n📋 Вміст поточної папки:")
    for item in os.listdir(current_dir):
        item_path = os.path.join(current_dir, item)
        if os.path.isdir(item_path):
            print(f"📁 {item}/")
        else:
            print(f"📄 {item}")
    return render(request, 'support/search_results.html', context)


def test_view(request):
    return HttpResponse("✅ Сайт працює! Базова функціональність OK")


def debug_urls(request):
    from django.urls import reverse, NoReverseMatch
    urls_to_check = [
        'support:home',
        'support:problem_list',
        'support:search',
        'support:problem_list_by_category'  # Якщо такий є
    ]

    results = []
    for url_name in urls_to_check:
        try:
            url = reverse(url_name)
            results.append(f"✅ {url_name} -> {url}")
        except NoReverseMatch as e:
            results.append(f"❌ {url_name} -> {e}")

    return HttpResponse("<br>".join(results))
