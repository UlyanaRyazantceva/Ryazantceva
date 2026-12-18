from django.db import models

class User(models.Model):
    class Role(models.TextChoices):
        USER = 'user', 'user'
        ADMIN = 'admin', 'admin'
    login = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=150)
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=150)
    email = models.CharField(max_length=150, unique=True)
    role = models.CharField(max_length=150, choices=Role.choices, default=Role.USER)
    class Meta:
        db_table = 'users'

class Application(models.Model):
    class Status(models.TextChoices):
        NEW = 'Новое', 'Новое'
        CONFIRM = 'Подтверждено', 'Подтверждено'
        DENIED = 'Отклонено', 'Отклонено'
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.CharField(max_length=150)
    number = models.CharField(max_length=150)
    status = models.CharField(max_length=150, choices=Status.choices, default=Status.NEW)
    class Meta:
        db_table = 'applications'
