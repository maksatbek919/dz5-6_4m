from django.db import models

class MainScreen(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок первого экрана")
    description = models.TextField(verbose_name="Описание/Подзаголовок")
    image = models.ImageField(upload_to='banner/', verbose_name="Баннерная картинка")

    class Meta:
        verbose_name = "Первый экран"
        verbose_name_plural = "Первый экран"


class AboutUs(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст о нас")
   
    image_1 = models.ImageField(upload_to='about/', verbose_name="Фото 1 (Большое)", blank=True, null=True)
    image_2 = models.ImageField(upload_to='about/', verbose_name="Фото 2 (Маленькое)", blank=True, null=True)

    class Meta:
        verbose_name = "О нас"
        verbose_name_plural = "О нас"


class HowToOrder(models.Model):
    step_number = models.IntegerField(verbose_name="Номер шага")
    title = models.CharField(max_length=255, verbose_name="Название шага")
    description = models.TextField(verbose_name="Описание шага")

    class Meta:
        verbose_name = "Как заказать (Шаг)"
        verbose_name_plural = "Как заказать (Шаги)"


class Contacts(models.Model):
    phone = models.CharField(max_length=50, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    address = models.CharField(max_length=255, verbose_name="Адрес")

    class Meta:
        verbose_name = "Контакты"
        verbose_name_plural = "Контакты"