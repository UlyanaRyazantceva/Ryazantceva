from django import forms 
from django.core.validators import RegexValidator
from .models import User, Application

login_v = RegexValidator(r'[a-zA-Z0-9]{6,}$', 'Только латиница и цифры')
password_v = RegexValidator(r'.{8,}$', 'Не менее 8 символов')
name_v = RegexValidator(r'[а-яА-Я\s]+$', 'Только кириллица и пробелы')
phone_v = RegexValidator(r'8\(\d{3}\)\d{3}-\d{2}-\d{2}$', '+7(ХХХ)ХХХ-ХХ-ХХ')

def field(cls, label, placeholder, widget_cls=None, **kw):
    widget_cls = widget_cls or cls.widget 
    return cls(label=label, widget=widget_cls(attrs={'placeholder': placeholder}), **kw)

class RegisterForm(forms.ModelForm):
    login = field(forms.CharField, 'Логин', 'Только латиница и цифры', validators=[login_v])
    password = field(forms.CharField, 'Пароль', 'Не менее 8 символов', widget_cls=forms.PasswordInput, validators=[password_v])
    name = field(forms.CharField, 'ФИО', 'Только кириллица и пробелы', validators=[name_v])
    phone = field(forms.CharField, 'Телефон', '+7(ХХХ)ХХХ-ХХ-ХХ', validators=[phone_v])
    email = field(forms.EmailField, 'Почта', 'Введите почту')
    class Meta:
        model = User
        fields = ['login', 'password', 'name', 'phone', 'email']
    def _unique(self, field, msg):
        if User.objects.filter(**{field: self.cleaned_data[field]}).exists():
            raise forms.ValidationError(msg)
    def clean_login(self):
        self._unique('login', 'Пользователь с таким логином уже существует')
        return self.cleaned_data['login']
    def clean_email(self):
        self._unique('email', 'Пользователь с таким email уже существует')
        return self.cleaned_data['email']

class LoginForm(forms.Form):
    login = field(forms.CharField, 'Логин', 'Только латиница и цифры')
    password = field(forms.CharField, 'Пароль', 'Не менее 8 символов', widget_cls=forms.PasswordInput)

class ApplicationForm(forms.ModelForm):
    description = field(forms.CharField, 'Описание нарушения', 'Введите описание')
    number = field(forms.CharField, 'Номер регистрации', 'Введите номер')
    class Meta:
        model = Application
        fields = ['description', 'number']