from django import forms

from .models import Boat, Country, Manufacturer, Order, Type

class BoatForm(forms.ModelForm):

    class Meta:
        model = Boat
        fields = [
            "name",
            "type",
            "year",
            "price",
            "color",
            "in_stock",
            "manufacturer",
        ]
        widgets = {
            "name": forms.TextInput(),
            "type": forms.Select(),
            "year": forms.TextInput(),
            "price": forms.TextInput(),
            "color": forms.TextInput(),
            "in_stock": forms.CheckboxInput(),
            "manufacturer": forms.Select(),
        }


class ManufacturerForm(forms.ModelForm):
    class Meta:
        model = Manufacturer
        fields = ["name", "country"]
        widgets = {
            "name": forms.TextInput(),
            "country": forms.Select(),
        }



class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["user", "status"]
        widgets = {
            "user": forms.Select(),
            "status": forms.Select(),
        }



class TypeForm(forms.ModelForm):
    class Meta:
        model = Type
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(),
            "description": forms.Textarea(attrs={"rows": 4}),
        }



class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ["country_name"]
        widgets = {
            "country_name": forms.TextInput(),
        }