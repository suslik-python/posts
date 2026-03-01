from django import forms
from .models import Post
from django.core.exceptions import ValidationError

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["text"]
        
        labels = {
            "text": "Ваши мысли",
        }
        
        help_texts = {
            "text": "Поделитесь чем-нибудь интересным с миром!"
        }
        
        widgets = {
            "text": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Напишите что-нибудь...",
                "rows": 4
            }),
        }

    def clean_text(self):
        text = self.cleaned_data.get("text")

        # 1. Проверка на слишком короткий текст
        if len(text) < 5:
            raise ValidationError("Это слишком коротко даже для Твиттера. Добавьте подробностей!")

        # 2. Проверка на CAPS LOCK (крик)
        if text.isupper():
            raise ValidationError("Не нужно кричать! Выключите Caps Lock.")

        # 3. Твоя логика с "представлением" (адаптированная)
        if "меня зовут" in text.lower():
            raise ValidationError("Ошибка: Это лента постов, а не вечер знакомств. Просто пиши пост!")

        return text