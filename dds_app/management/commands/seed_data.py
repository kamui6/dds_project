from datetime import date, timedelta

from django.core.management.base import BaseCommand

from dds_app.models import Status, Type, Category, Subcategory, Transaction


class Command(BaseCommand):
    help = 'Заполняет базу демонстрационными данными (статусы, типы, категории, подкатегории, записи)'

    def handle(self, *args, **options):
        statuses = {name: Status.objects.get_or_create(name=name)[0] for name in ['Бизнес', 'Личное', 'Налог']}

        income = Type.objects.get_or_create(name='Пополнение')[0]
        expense = Type.objects.get_or_create(name='Списание')[0]

        infra = Category.objects.get_or_create(name='Инфраструктура', type=expense)[0]
        marketing = Category.objects.get_or_create(name='Маркетинг', type=expense)[0]
        sales = Category.objects.get_or_create(name='Продажи', type=income)[0]

        vps = Subcategory.objects.get_or_create(name='VPS', category=infra)[0]
        proxy = Subcategory.objects.get_or_create(name='Proxy', category=infra)[0]
        farpost = Subcategory.objects.get_or_create(name='Farpost', category=marketing)[0]
        avito = Subcategory.objects.get_or_create(name='Avito', category=marketing)[0]
        deals = Subcategory.objects.get_or_create(name='Сделки', category=sales)[0]

        if not Transaction.objects.exists():
            today = date.today()
            Transaction.objects.create(
                created_date=today, status=statuses['Бизнес'], type=expense,
                category=infra, subcategory=vps, amount=990, comment='Оплата VPS-сервера за месяц'
            )
            Transaction.objects.create(
                created_date=today - timedelta(days=1), status=statuses['Бизнес'], type=expense,
                category=marketing, subcategory=avito, amount=5000, comment='Реклама на Avito'
            )
            Transaction.objects.create(
                created_date=today - timedelta(days=2), status=statuses['Бизнес'], type=income,
                category=sales, subcategory=deals, amount=45000, comment='Оплата от клиента'
            )
            Transaction.objects.create(
                created_date=today - timedelta(days=3), status=statuses['Налог'], type=expense,
                category=infra, subcategory=proxy, amount=300, comment=''
            )

        self.stdout.write(self.style.SUCCESS('Демо-данные успешно загружены.'))
