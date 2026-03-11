from django.db import models
from django.utils.text import slugify
from ckeditor.fields import RichTextField


class Category(models.Model):
    name = models.CharField('Назва категорії', max_length=200)
    slug = models.SlugField('URL', unique=True, blank=True)
    icon = models.CharField('Іконка (клас FontAwesome)', max_length=100, blank=True,
                            help_text='Наприклад: fas fa-home')
    image = models.ImageField('Зображення категорії', upload_to='categories/', blank=True, null=True)
    description = models.TextField('Опис', blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Категорія'
        verbose_name_plural = 'Категорії'
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Problem(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Легка'),
        ('medium', 'Середня'),
        ('hard', 'Складна'),
    ]

    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категорія')
    title = models.CharField('Заголовок проблеми', max_length=300)
    slug = models.SlugField('URL', unique=True, blank=True)
    description = RichTextField('Опис проблеми')
    difficulty = models.CharField('Складність', max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    icon = models.CharField('Іконка проблеми', max_length=100, blank=True,
                            help_text='Наприклад: fas fa-wrench')
    main_image = models.ImageField('Головне зображення', upload_to='problems/', blank=True, null=True)
    is_active = models.BooleanField('Активна', default=True)
    order = models.PositiveIntegerField('Порядок', default=0)
    created_at = models.DateTimeField('Створено', auto_now_add=True)
    updated_at = models.DateTimeField('Оновлено', auto_now=True)

    class Meta:
        verbose_name = 'Проблема'
        verbose_name_plural = 'Проблеми'
        ordering = ['order', 'created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class SolutionStep(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, verbose_name='Проблема', related_name='steps')
    title = models.CharField('Заголовок кроку', max_length=200)
    description = RichTextField('Опис кроку')
    image = models.ImageField('Зображення', upload_to='steps/', blank=True, null=True)
    video_url = models.URLField('URL відео', blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Крок рішення'
        verbose_name_plural = 'Кроки рішення'
        ordering = ['order']

    def __str__(self):
        return f"{self.problem.title} - Крок {self.order}"


class AdditionalImage(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, verbose_name='Проблема',
                                related_name='additional_images')
    image = models.ImageField('Додаткове зображення', upload_to='additional/')
    caption = models.CharField('Підпис', max_length=200, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Додаткове зображення'
        verbose_name_plural = 'Додаткові зображення'
        ordering = ['order']

    def __str__(self):
        return f"Зображення для {self.problem.title}"


class FAQ(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, verbose_name='Проблема', related_name='faqs')
    question = models.CharField('Питання', max_length=300)
    answer = RichTextField('Відповідь')
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQ'
        ordering = ['order']

    def __str__(self):
        return self.question
