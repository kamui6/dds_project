from rest_framework import serializers

from .models import Status, Type, Category, Subcategory, Transaction


class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = ['id', 'name']


class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = ['id', 'name']


class CategorySerializer(serializers.ModelSerializer):
    type_name = serializers.CharField(source='type.name', read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'type', 'type_name']


class SubcategorySerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Subcategory
        fields = ['id', 'name', 'category', 'category_name']


class TransactionSerializer(serializers.ModelSerializer):
    status_name = serializers.CharField(source='status.name', read_only=True)
    type_name = serializers.CharField(source='type.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    subcategory_name = serializers.CharField(source='subcategory.name', read_only=True)

    class Meta:
        model = Transaction
        fields = [
            'id', 'created_date', 'status', 'status_name', 'type', 'type_name',
            'category', 'category_name', 'subcategory', 'subcategory_name',
            'amount', 'comment',
        ]

    def validate(self, attrs):
        """
        Дублируем серверную валидацию логических зависимостей
        (категория -> тип, подкатегория -> категория), т.к. модельный
        full_clean() тоже сработает, но явная ошибка тут даёт более
        понятный ответ API.
        """
        category = attrs.get('category') or getattr(self.instance, 'category', None)
        type_ = attrs.get('type') or getattr(self.instance, 'type', None)
        subcategory = attrs.get('subcategory') or getattr(self.instance, 'subcategory', None)

        errors = {}
        if category and type_ and category.type_id != type_.id:
            errors['category'] = 'Выбранная категория не относится к выбранному типу.'
        if subcategory and category and subcategory.category_id != category.id:
            errors['subcategory'] = 'Выбранная подкатегория не относится к выбранной категории.'
        if errors:
            raise serializers.ValidationError(errors)
        return attrs
