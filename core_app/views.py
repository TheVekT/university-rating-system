from datetime import date
from django.shortcuts import render, get_object_or_404
from django.db.models import Sum, Q
from django.db.models.functions import Coalesce
from django.views.decorators.cache import cache_page
from .utils import get_current_academic_year, get_previous_academic_year
from .models import Teacher

@cache_page(60 * 5)
def leaderboard(request):
    current_yr = get_current_academic_year()
    prev_yr = get_previous_academic_year()

    selected_year = request.GET.get('year', current_yr)

    if selected_year not in [current_yr, prev_yr]:
        selected_year = current_yr

    teachers = Teacher.objects.filter(is_active=True).annotate(
        total_score=Coalesce(
            Sum('activities__scored_points', filter=Q(activities__academic_year=selected_year)),
            0
        )
    ).order_by('-total_score')

    return render(request, 'core_app/index.html', {
        'teachers': teachers,
        'selected_year': selected_year,
        'current_year': current_yr,
        'previous_year': prev_yr
    })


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