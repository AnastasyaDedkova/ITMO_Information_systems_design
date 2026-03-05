from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from .models import Application

class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        min_length=8
    )
    password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ['username']   # username будет хранить ФИО
        labels = {'username': 'ФИО'}

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError('Пользователь с таким ФИО уже существует.')
        return username

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password1')
        p2 = cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise ValidationError('Пароли не совпадают.')
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        exclude = ['user', 'created_at', 'updated_at']
        widgets = {
            'abstract': forms.Textarea(attrs={'rows': 5}),
        }
        labels = {
            'title': 'Название проекта',
            'project_type': 'Тип проекта',
            'direction': 'Направление',
            'abstract': 'Аннотация',
            'presentation_file': 'Файл презентации (PDF)',
            'description_file': 'Файл описания (PDF)',
        }
        help_texts = {
            'presentation_file': 'Загрузите файл в формате PDF',
            'description_file': 'Загрузите файл в формате PDF',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем валидаторы для полей файлов
        self.fields['presentation_file'].validators.append(
            FileExtensionValidator(allowed_extensions=['pdf'])
        )
        self.fields['description_file'].validators.append(
            FileExtensionValidator(allowed_extensions=['pdf'])
        )
        # Делаем поля обязательными (они и так обязательные в модели)
        self.fields['presentation_file'].required = True
        self.fields['description_file'].required = True