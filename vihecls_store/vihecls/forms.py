from django import forms
from django.forms import widgets
from .models import Boat, Manufacturer, Order, Type, Country

# Базовые виджеты

# - TextInput - однострочный текст
# - NumberInput - число
# - EmailInput - email с валидацией
# - URLInput - URL с валидацией
# - PasswordInput - пароль (скрывает ввод)
# - HiddenInput - скрытое поле
# - Textarea - многострочный текст

# - Выбор значений

# - Select - выпадающий список
# - SelectMultiple - множественный выбор
# - RadioSelect - радиокнопки
# - CheckboxSelectMultiple - чекбоксы
# - NullBooleanSelect - выпадающий список для BooleanField с null

# - Дата и время

# - DateInput - дата
# - DateTimeInput - дата и время
# - TimeInput - время
# - SplitDateTimeWidget - раздельный ввод даты и времени
# - SelectDateWidget - три выпадающих списка (год, месяц, день)

# - Файлы и медиа

# - FileInput - загрузка файла
# - ClearableFileInput - загрузка файла с возможностью очистки

# - Специальные

# - CheckboxInput - одиночный чекбокс
# - MultipleHiddenInput - несколько скрытых полей
# - SplitHiddenDateTimeWidget - скрытые поля для даты и времени

class BoatForm(forms.ModelForm):

    class Meta:
        model = Boat
        fields = [
            'name', 'type', 'year', 'price',
            'color', 'in_stock', 'manufacturer'
        ]
        widgets = {
            'name': forms.TextInput(),
            'type': forms.Select,
            'year': forms.NumberInput(),
            'price': forms.NumberInput(),
            'color': forms.TextInput(),
            'in_stock': forms.CheckboxInput(),
            'manufacturer': forms.Select
        }

class ManufacturerForm(forms.ModelForm):
    
    class Meta:
        model = Manufacturer
        fields = [
            'name', ' country'
        ]
        widgets = {
            'name': forms.TextInput(),
            'country': forms.Select
        }

class OrderForm(forms.ModelForm):

    class Meta:
        model = Order
        fields = [
            'user', 'order_date', 'status'
        ]
        widgets = {
            'user': forms.Select,
            'order_date': forms.DateTimeInput(),
            'status': forms.Select
        }

class TypeForm(forms.ModelForm):

    class Meta:
        model = Type
        fields = [
            'name', 'description'
        ]
        widgets = {
            'name': forms.TextInput(),
            'description': forms.Textarea()
        }

class  CountryForm(forms.ModelForm):

    class Meta:
        model = Country
        fields = [
            'country_name'
        ]
        widgets = {
            'country_name': forms.TextInput()
        }