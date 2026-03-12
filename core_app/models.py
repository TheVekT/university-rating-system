from django.db import models
from datetime import date


class Department(models.Model):
    name = models.CharField(max_length=255, verbose_name="Назва кафедри")

    def __str__(self):
        return self.name

class Teacher(models.Model):
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    middle_name = models.CharField(max_length=50, verbose_name="По батькові")
    position = models.CharField(max_length=150, verbose_name="Посада")
    departments = models.ManyToManyField(Department, related_name='teachers', verbose_name="Кафедри")
    birth_date = models.DateField(verbose_name="Дата народження", null=True, blank=True)
    profile_picture = models.ImageField(upload_to='teachers_photos/', blank=True, null=True, verbose_name="Фото профілю")
    is_active = models.BooleanField(default=True, verbose_name="Активний")

    @property
    def age(self):
        if self.birth_date:
            today = date.today()
            return today.year - self.birth_date.year - (
                        (today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        return None

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}"

class ActivityCategory(models.Model):
    name = models.CharField(max_length=255, verbose_name="Назва")
    max_score = models.PositiveIntegerField(verbose_name="Максимальний бал")

    def __str__(self):
        return f"{self.name} (Макс: {self.max_score})"

class ActivityRecord(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='activities', verbose_name="Викладач")
    category = models.ForeignKey(ActivityCategory, on_delete=models.PROTECT, verbose_name="Категорія діяльності")
    description = models.TextField(verbose_name="Опис роботи")
    scored_points = models.PositiveIntegerField(verbose_name="Нарахований бал")
    date = models.DateField(auto_now_add=True, verbose_name="Дата внесення")
    academic_year = models.CharField(max_length=9, verbose_name="Навчальний рік")

    def __str__(self):
        return f"{self.teacher.last_name} - {self.category.name} ({self.scored_points} балів)"