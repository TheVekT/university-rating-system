from datetime import date
from django.shortcuts import render, get_object_or_404
from django.db.models import Sum, Q
from django.db.models.functions import Coalesce
from django.core.cache import cache
from django.http import HttpResponse
from .utils import get_current_academic_year, get_previous_academic_year
from .models import Teacher, Department

def leaderboard(request):
    current_yr = get_current_academic_year()
    prev_yr = get_previous_academic_year()

    selected_year = request.GET.get('year', current_yr)
    if selected_year not in [current_yr, prev_yr]:
        selected_year = current_yr

    selected_dept_id = request.GET.get('department')

    html_cache_key = f"leaderboard_html_{selected_year}"
    data_cache_key = f"leaderboard_data_{selected_year}"
    depts_cache_key = "all_departments"

    if not selected_dept_id:
        cached_html = cache.get(html_cache_key)
        if cached_html:
            return HttpResponse(cached_html)

    departments = cache.get(depts_cache_key)
    if not departments:
        departments = list(Department.objects.all())
        cache.set(depts_cache_key, departments, 60 * 60)

    teachers = cache.get(data_cache_key)
    if not teachers:
        teachers_qs = Teacher.objects.filter(is_active=True).prefetch_related('departments').annotate(
            total_score=Coalesce(
                Sum('activities__scored_points', filter=Q(activities__academic_year=selected_year)),
                0
            )
        ).order_by('-total_score')

        teachers = list(teachers_qs)
        cache.set(data_cache_key, teachers, 60 * 5)

    parsed_dept_id = None
    if selected_dept_id and selected_dept_id.isdigit():
        parsed_dept_id = int(selected_dept_id)
        teachers = [t for t in teachers if any(d.id == parsed_dept_id for d in t.departments.all())]

    response = render(request, 'core_app/index.html', {
        'teachers': teachers,
        'departments': departments,
        'selected_year': selected_year,
        'current_year': current_yr,
        'previous_year': prev_yr,
        'selected_dept_id': parsed_dept_id
    })

    if not selected_dept_id:
        cache.set(html_cache_key, response.content, 60 * 5)

    return response


def teacher_profile(request, pk):
    teacher = get_object_or_404(Teacher.objects.prefetch_related('departments'), pk=pk)
    records = teacher.activities.select_related('category').order_by('-date')

    total_score = records.aggregate(total=Coalesce(Sum('scored_points'), 0))['total']

    context = {
        'teacher': teacher,
        'records': records,
        'total_score': total_score
    }
    return render(request, 'core_app/profile.html', context)