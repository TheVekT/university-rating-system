from datetime import date

def get_current_academic_year():
    """Визначає поточний навчальний рік на основі місяця."""
    today = date.today()
    if today.month <= 6:
        return f"{today.year - 1}-{today.year}"
    return f"{today.year}-{today.year + 1}"

def get_previous_academic_year():
    """Повертає рядок минулого навчального року."""
    current = get_current_academic_year()
    start_year, end_year = map(int, current.split('-'))
    return f"{start_year - 1}-{end_year - 1}"