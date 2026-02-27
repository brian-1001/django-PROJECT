from django import forms
from . models import Student
class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=('first_name','last_name','age', 'course', 'email', 'phone')
        widgets={
            'first_name':forms.TextInput(attrs={'class':'form-control','placeholder':'enter a name'}),
            'last_name':forms.TextInput(attrs={'class':'form-control','placeholder':'enter a name'}),
            'age':forms.NumberInput(attrs={'class':'form-control','placeholder':'enter  age'}),
            'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'enter email'}),
            'phone':forms.NumberInput(attrs={'class':'form-control','placeholder':'enter phone'}),
            'course':forms.Select(choices=[
                ('MIT','MIT'),
                ('Cyber Security','Cyber Security'),
                ('Data Science','Data Science'),
                ('Artificial  Intellegence','Artificial  Intellegence'),
            ],attrs={'class':'form-control'}
            )
        }

