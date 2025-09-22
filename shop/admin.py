from django.contrib import admin
from .models import Course, Category


admin.site.site_header = "Courses Admin"
admin.site.site_title = "My Courses"
admin.site.index_title = "Welcome to the Courses admin area"


class CourseAdmin(admin.ModelAdmin): 
    list_display = ('title', 'price', 'category')  # поля, отображаемые во вкладке (1), ссылка на объект остаётся в первом поле


class CoursesInline(admin.TabularInline):  # привязывает Модель к таблице
    model = Course  # Модель
    exclude = ['created_at']  # убирает поля, при отображении на странице
    extra = 1  # кол-во пустых рядов, доступных для создания нового объекта


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    fieldsets = [  # таблица. Описывает отображение информации о Модели на странице 
        (None, {'fields': ['title']}),
        ('Dates', {
            'fields': ['created_at'],
            'classes': ['collapse']
        })
    ]
    inlines = [CoursesInline]  # привязка Модели к классу с таблицей


admin.site.register(Category, CategoryAdmin)
admin.site.register(Course, CourseAdmin)    # вкладка (1)