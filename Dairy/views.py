from datetime import timedelta

from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import MilkCollectionForm
from .models import MilkCollectionRecord


def _get_muster_summary(records):
    summary = {}
    for record in records:
        day = record.collection_date
        if day not in summary:
            summary[day] = {
                'date': day,
                'morning_liters': 0,
                'night_liters': 0,
                'cow_liters': 0,
                'buffalo_liters': 0,
                'bill': 0,
            }

        day_summary = summary[day]
        if record.shift == 'Morning':
            day_summary['morning_liters'] += record.milk_liters
        else:
            day_summary['night_liters'] += record.milk_liters

        if record.animal_type == 'Cow':
            day_summary['cow_liters'] += record.milk_liters
        else:
            day_summary['buffalo_liters'] += record.milk_liters

        day_summary['bill'] += record.total_bill

    return [summary[day] for day in sorted(summary.keys(), reverse=True)][:10]


def home(request):
    records = MilkCollectionRecord.objects.order_by('-collection_date', '-created_at')
    total_milk = records.aggregate(total=Sum('milk_liters'))['total'] or 0
    total_bill = records.aggregate(total=Sum('total_bill'))['total'] or 0
    morning_liters = records.filter(shift='Morning').aggregate(total=Sum('milk_liters'))['total'] or 0
    night_liters = records.filter(shift='Night').aggregate(total=Sum('milk_liters'))['total'] or 0
    cow_liters = records.filter(animal_type='Cow').aggregate(total=Sum('milk_liters'))['total'] or 0
    buffalo_liters = records.filter(animal_type='Buffalo').aggregate(total=Sum('milk_liters'))['total'] or 0

    start_day = timezone.now().date() - timedelta(days=9)
    muster_records = MilkCollectionRecord.objects.filter(collection_date__gte=start_day).order_by('-collection_date')
    muster = _get_muster_summary(muster_records)

    if request.method == 'POST':
        form = MilkCollectionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Milk collection entry saved successfully.')
            return redirect('home')
    else:
        form = MilkCollectionForm(initial={'collection_date': timezone.now().date()})

    context = {
        'form': form,
        'records': records[:15],
        'muster': muster,
        'total_farmers': records.count(),
        'total_milk': total_milk,
        'total_bill': total_bill,
        'morning_liters': morning_liters,
        'night_liters': night_liters,
        'cow_liters': cow_liters,
        'buffalo_liters': buffalo_liters,
    }
    return render(request, 'Dairy/home.html', context)
