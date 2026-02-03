from django.db import models
from django.contrib.auth.models import User

# Шпаргалка по типам полей Django:
# - CharField: строка ограниченной длины (max_length). Для имён/названий/коротких текстов.
# - EmailField: строка с валидацией формата email.
# - ForeignKey: связь "многие-к-одному" (ссылка на запись другой модели/таблицы).
#   on_delete задаёт поведение при удалении связанной записи (например CASCADE — удалить зависимые).
# - DateTimeField: дата и время. auto_now_add=True — проставить при создании; auto_now=True — обновлять при каждом сохранении.
# - BooleanField: логическое True/False (часто с default=...).
# - PositiveIntegerField: целое число >= 0 (удобно для количества/счётчиков).


'''class User(models.Model):
    """Пользователь системы (клиент).

    Хранит базовые контактные данные и хэш пароля.
    Используется как владелец заказов (связь: User -> Order).
    """
    name = models.CharField(unique=True, max_length=255)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    phone = models.CharField(max_length=11)'''


class Boat(models.Model):
    """Товар: лодка/катер, который продаётся в магазине.

    Содержит основные характеристики (тип, год/дата, цена, цвет, наличие)
    и связь с производителем.
    """
    name = models.CharField(unique=True, max_length=255)
    # Тип лодки (например: катер, яхта и т.п.)
    type = models.ForeignKey('Type', on_delete=models.CASCADE, related_name='boats')
    # Год/дата выпуска (сейчас хранится как DateTimeField; при желании можно заменить на IntegerField)
    year = models.DateTimeField()
    price = models.DecimalField(max_digits=10, decimal_places=0)
    color = models.CharField(max_length=50, default='белый')
    # Есть ли товар на складе/в наличии
    in_stock = models.BooleanField(default=True)
    # Производитель лодки
    manufacturer = models.ForeignKey('Manufacturer', on_delete=models.CASCADE, related_name='boats')

    def __str__(self):
        return f'{self.name}'

class Manufacturer(models.Model):
    """Производитель лодок (бренд/компания).

    Нужен для группировки товаров по производителю и хранения страны происхождения.
    """
    name = models.CharField(unique=True, max_length=255)
    # Страна производителя
    country = models.ForeignKey('Country', on_delete=models.CASCADE, related_name='manufacturers')

    def __str__(self):
        return f'{self.name}'

class Order(models.Model):
    """Заказ пользователя.

    Хранит дату создания, итоговую сумму, статус и связь с пользователем.
    Позиции заказа хранятся отдельно в OrderItem.
    """
    # Кто оформил заказ
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    # Дата/время создания заказа
    order_date = models.DateTimeField(auto_now_add=True)
    # Текущий статус заказа
    status = models.ForeignKey('Status', on_delete=models.CASCADE, related_name='orders')

    def __str__(self):
        return f'Order #{self.id} by {self.user}'

class Status(models.Model):
    """Справочник статусов заказа.

    Примеры: "Новый", "Оплачен", "В обработке", "Отправлен", "Отменён".
    Используется в модели Order.
    """
    status_name = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.status_name

class OrderItem(models.Model):
    """Позиция заказа (строка заказа).

    Связывает конкретный заказ (Order) и выбранный товар (Boat),
    и хранит количество.
    """
    order = models.ForeignKey('Order', on_delete=models.CASCADE, related_name='order_items')
    boat = models.ForeignKey('Boat', on_delete=models.CASCADE, related_name='order_items')
    # Количество единиц товара в заказе
    count = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.count} x {self.boat}'

class Type(models.Model):
    """Справочник типов лодок.

    Например: "катер", "яхта", "лодка ПВХ" и т.п.
    Используется в Boat.type.
    """
    name = models.CharField(unique=True, max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.name

class Country(models.Model):
    """Справочник стран.

    Используется для указания страны производителя (Manufacturer.country).
    """
    country_name = models.CharField(unique=True, max_length=255)
    
    def __str__(self):
        return self.country_name