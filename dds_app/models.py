from django.core.exceptions import ValidationError
from django.db import models


class Status(models.Model):
    """Справочник статусов: Бизнес, Личное, Налог и т.д. (расширяемый)."""
    name = models.CharField('Название', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Статус'
        verbose_name_plural = 'Статусы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Type(models.Model):
    """Справочник типов операций: Пополнение, Списание и т.д. (расширяемый)."""
    name = models.CharField('Название', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Тип'
        verbose_name_plural = 'Типы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Category(models.Model):
    """Справочник категорий. Каждая категория привязана к конкретному типу."""
    name = models.CharField('Название', max_length=150)
    type = models.ForeignKey(
        Type, on_delete=models.CASCADE, related_name='categories', verbose_name='Тип'
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['type__name', 'name']
        unique_together = ('name', 'type')

    def __str__(self):
        return f'{self.name} ({self.type.name})'


class Subcategory(models.Model):
    """Справочник подкатегорий. Каждая подкатегория привязана к конкретной категории."""
    name = models.CharField('Название', max_length=150)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name='subcategories', verbose_name='Категория'
    )

    class Meta:
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'
        ordering = ['category__name', 'name']
        unique_together = ('name', 'category')

    def __str__(self):
        return f'{self.name} ({self.category.name})'


class Transaction(models.Model):
    """Запись о движении денежных средств (ДДС)."""
    created_date = models.DateField('Дата создания записи')
    status = models.ForeignKey(
        Status, on_delete=models.PROTECT, related_name='transactions', verbose_name='Статус'
    )
    type = models.ForeignKey(
        Type, on_delete=models.PROTECT, related_name='transactions', verbose_name='Тип'
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name='transactions', verbose_name='Категория'
    )
    subcategory = models.ForeignKey(
        Subcategory, on_delete=models.PROTECT, related_name='transactions', verbose_name='Подкатегория'
    )
    amount = models.DecimalField(
        'Сумма', max_digits=12, decimal_places=2,
        help_text='Сумма в рублях, например 1000.00'
    )
    comment = models.TextField('Комментарий', blank=True, default='')

    class Meta:
        verbose_name = 'Запись ДДС'
        verbose_name_plural = 'Записи ДДС'
        ordering = ['-created_date', '-id']

    def __str__(self):
        return f'{self.created_date} | {self.type} | {self.category} | {self.amount} р.'

    def clean(self):
        """
        Бизнес-правила (логические зависимости между сущностями):
        - категория должна относиться к выбранному типу;
        - подкатегория должна относиться к выбранной категории.
        """
        errors = {}
        if self.category_id and self.type_id and self.category.type_id != self.type_id:
            errors['category'] = 'Выбранная категория не относится к выбранному типу.'
        if self.subcategory_id and self.category_id and self.subcategory.category_id != self.category_id:
            errors['subcategory'] = 'Выбранная подкатегория не относится к выбранной категории.'
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
