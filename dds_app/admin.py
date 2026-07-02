from django.contrib import admin

from .models import Status, Type, Category, Subcategory, Transaction


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


class SubcategoryInline(admin.TabularInline):
    model = Subcategory
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'type')
    list_filter = ('type',)
    search_fields = ('name',)
    inlines = [SubcategoryInline]


@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'get_type')
    list_filter = ('category__type', 'category')
    search_fields = ('name',)

    @admin.display(description='Тип')
    def get_type(self, obj):
        return obj.category.type


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'created_date', 'status', 'type', 'category', 'subcategory', 'amount',
    )
    list_filter = ('status', 'type', 'category', 'subcategory', 'created_date')
    search_fields = ('comment',)
    date_hierarchy = 'created_date'
    autocomplete_fields = []

    class Media:
        # Каскадная фильтрация категория -> подкатегория и тип -> категория
        # в стандартной админке реализована через JS (см. static/dds_app/js/admin_cascade.js)
        js = ('dds_app/js/admin_cascade.js',)
