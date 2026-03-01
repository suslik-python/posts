from django.db import models

class Post(models.Model):
    text = models.TextField(verbose_name="Текст поста")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Показываем первые 20 символов и дату
        return f"{self.text[:20]}... | Опубликовано: {self.created_at.strftime('%d.%m %H:%M')}"