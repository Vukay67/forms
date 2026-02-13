from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "price", "description"]

        labels = {
            "name": "Название товара",
            "price": "Цена",
            "description": "Описание",
        }

        help_texts = {
            "name": "Введите название товара"
        }