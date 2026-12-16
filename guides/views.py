import calendar
from datetime import date

from django.shortcuts import render
from django.utils import timezone

from campus.models import Department
from .models import Category, Deadline, FAQ, Guideline


def guidelines_list(request):
    category_id = request.GET.get("category")
    dept_id = request.GET.get("department")

    guidelines = Guideline.objects.select_related("category", "department").all()
    if category_id:
        guidelines = guidelines.filter(category_id=category_id)
    if dept_id:
        guidelines = guidelines.filter(department_id=dept_id)

    categories = Category.objects.filter(kind__iexact="guideline")
    departments = Department.objects.all()

    return render(
        request,
        "guides/guidelines_list.html",
        {
            "guidelines": guidelines,
            "categories": categories,
            "departments": departments,
            "selected_category": category_id,
            "selected_department": dept_id,
        },
    )


def deadlines_calendar(request):
    now = timezone.now()
    year = int(request.GET.get("year", now.year))
    month = int(request.GET.get("month", now.month))

    if month < 1:
        month = 12
        year -= 1
    elif month > 12:
        month = 1
        year += 1

    deadlines = Deadline.objects.select_related("category", "department").all()
    upcoming_deadlines = deadlines.filter(due_date__gte=now)
    past_deadlines = deadlines.filter(due_date__lt=now).order_by("-due_date")

    month_deadlines = deadlines.filter(due_date__year=year, due_date__month=month)
    deadlines_by_day = {}
    for dl in month_deadlines:
        local_dt = timezone.localtime(dl.due_date)
        deadlines_by_day.setdefault(local_dt.day, []).append(dl)

    cal = calendar.Calendar(firstweekday=0)
    weeks = []
    for week in cal.monthdayscalendar(year, month):
        week_cells = []
        for day_num in week:
            week_cells.append(
                {
                    "day": day_num,
                    "deadlines": deadlines_by_day.get(day_num, []),
                    "is_today": (
                        day_num == now.day
                        and month == now.month
                        and year == now.year
                    ),
                }
            )
        weeks.append(week_cells)

    prev_month, prev_year = (12, year - 1) if month == 1 else (month - 1, year)
    next_month, next_year = (1, year + 1) if month == 12 else (month + 1, year)

    return render(
        request,
        "guides/deadlines_calendar.html",
        {
            "upcoming_deadlines": upcoming_deadlines,
            "past_deadlines": past_deadlines,
            "weeks": weeks,
            "month_name": date(year, month, 1).strftime("%B"),
            "year": year,
            "prev_month": prev_month,
            "prev_year": prev_year,
            "next_month": next_month,
            "next_year": next_year,
            "now": now,
        },
    )


def faq_list(request):
    category_id = request.GET.get("category")
    faqs = FAQ.objects.select_related("category").all()
    if category_id:
        faqs = faqs.filter(category_id=category_id)

    categories = Category.objects.filter(kind__iexact="faq")

    return render(
        request,
        "guides/faq_list.html",
        {
            "faqs": faqs,
            "categories": categories,
            "selected_category": category_id,
        },
    )
