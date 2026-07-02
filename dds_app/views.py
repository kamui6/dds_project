from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Status, Type, Category, Subcategory, Transaction
from .forms import (
    TransactionForm, StatusForm, TypeForm, CategoryForm, SubcategoryForm,
)


def transaction_list(request):
    """Главная страница: таблица записей ДДС + фильтры по дате/статусу/типу/категории/подкатегории."""
    qs = Transaction.objects.select_related('status', 'type', 'category', 'subcategory').all()

    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    status_id = request.GET.get('status')
    type_id = request.GET.get('type')
    category_id = request.GET.get('category')
    subcategory_id = request.GET.get('subcategory')

    if date_from:
        qs = qs.filter(created_date__gte=date_from)
    if date_to:
        qs = qs.filter(created_date__lte=date_to)
    if status_id:
        qs = qs.filter(status_id=status_id)
    if type_id:
        qs = qs.filter(type_id=type_id)
    if category_id:
        qs = qs.filter(category_id=category_id)
    if subcategory_id:
        qs = qs.filter(subcategory_id=subcategory_id)

    total = sum(t.amount for t in qs)

    context = {
        'transactions': qs,
        'statuses': Status.objects.all(),
        'types': Type.objects.all(),
        'categories': Category.objects.filter(id=category_id) if category_id else Category.objects.filter(type_id=type_id) if type_id else Category.objects.all(),
        'subcategories': Subcategory.objects.filter(category_id=category_id) if category_id else Subcategory.objects.all(),
        'filters': {
            'date_from': date_from or '',
            'date_to': date_to or '',
            'status': status_id or '',
            'type': type_id or '',
            'category': category_id or '',
            'subcategory': subcategory_id or '',
        },
        'total': total,
    }
    return render(request, 'dds_app/transaction_list.html', context)


def transaction_create(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись успешно создана.')
            return redirect('transaction_list')
    else:
        from datetime import date
        form = TransactionForm(initial={'created_date': date.today()})
    return render(request, 'dds_app/transaction_form.html', {'form': form, 'title': 'Новая запись'})


def transaction_edit(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись успешно обновлена.')
            return redirect('transaction_list')
    else:
        form = TransactionForm(instance=transaction)
    return render(request, 'dds_app/transaction_form.html', {'form': form, 'title': 'Редактирование записи'})


@require_POST
def transaction_delete(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    transaction.delete()
    messages.success(request, 'Запись удалена.')
    return redirect('transaction_list')


# ---------- Управление справочниками ----------

def references(request):
    context = {
        'statuses': Status.objects.all(),
        'types': Type.objects.all(),
        'categories': Category.objects.select_related('type').all(),
        'subcategories': Subcategory.objects.select_related('category', 'category__type').all(),
        'status_form': StatusForm(),
        'type_form': TypeForm(),
        'category_form': CategoryForm(),
        'subcategory_form': SubcategoryForm(),
    }
    return render(request, 'dds_app/references.html', context)


def _handle_ref_form(request, form_class, redirect_url='references'):
    form = form_class(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, 'Сохранено.')
    else:
        messages.error(request, f'Ошибка: {form.errors.as_text()}')
    return redirect(redirect_url)


@require_POST
def status_create(request):
    return _handle_ref_form(request, StatusForm)


@require_POST
def status_delete(request, pk):
    get_object_or_404(Status, pk=pk).delete()
    messages.success(request, 'Статус удалён.')
    return redirect('references')


@require_POST
def type_create(request):
    return _handle_ref_form(request, TypeForm)


@require_POST
def type_delete(request, pk):
    get_object_or_404(Type, pk=pk).delete()
    messages.success(request, 'Тип удалён.')
    return redirect('references')


@require_POST
def category_create(request):
    return _handle_ref_form(request, CategoryForm)


@require_POST
def category_delete(request, pk):
    get_object_or_404(Category, pk=pk).delete()
    messages.success(request, 'Категория удалена.')
    return redirect('references')


@require_POST
def subcategory_create(request):
    return _handle_ref_form(request, SubcategoryForm)


@require_POST
def subcategory_delete(request, pk):
    get_object_or_404(Subcategory, pk=pk).delete()
    messages.success(request, 'Подкатегория удалена.')
    return redirect('references')
