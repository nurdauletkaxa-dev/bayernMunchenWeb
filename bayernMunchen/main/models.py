from django.db import models

class Player(models.Model):
    name = models.CharField("Имя", max_length=120)
    position = models.CharField("Позиция", max_length=50, blank=True)
    number = models.PositiveIntegerField("Номер", blank=True, null=True)
    nationality = models.CharField("Гражданство", max_length=80, blank=True)
    photo = models.ImageField("Фото", upload_to="players/", blank=True, null=True)
    active = models.BooleanField("В составе", default=True)
    description = models.TextField("Описание", blank=True)
    achievements = models.TextField("Достижения", blank=True)

    def __str__(self):
        return f"{self.name}#{self.number}" if self.number else self.name

    class Meta:
        verbose_name = "Игрок"
        verbose_name_plural = "Игроки"


class Trophy(models.Model):
    name = models.CharField("Название", max_length=150)
    year = models.CharField("Год(ы)", max_length=50, blank=True)
    image = models.ImageField("Фото трофея", upload_to="trophies/", blank=True, null=True)
    description = models.TextField("Описание", blank=True)

    def __str__(self):
        return f"{self.name} {self.year}" if self.year else self.name

    class Meta:
        verbose_name = "Трофей"
        verbose_name_plural = "Трофеи"


class HistoryEvent(models.Model):
    year = models.CharField("Год(ы)", max_length=20)
    title = models.CharField("Заголовок", max_length=200)
    text = models.TextField("Текст")

    def __str__(self):
        return f"{self.year} — {self.title}"

    class Meta:
        verbose_name = "Событие истории"
        verbose_name_plural = "История клуба"
