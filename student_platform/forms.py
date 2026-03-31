from django import forms
from django.contrib.auth.models import User
from student_platform.models import Profile

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'phone', 'branch', 'bio', 'avatar']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'w-full p-4 rounded-2xl bg-white/10 border border-white/20 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-400', 'placeholder': 'Full Name'}),
            'phone': forms.TextInput(attrs={'class': 'w-full p-4 rounded-2xl bg-white/10 border border-white/20 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-400', 'placeholder': 'Contact Number'}),
            'branch': forms.TextInput(attrs={'class': 'w-full p-4 rounded-2xl bg-white/10 border border-white/20 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-400', 'placeholder': 'Branch/Department'}),
            'bio': forms.Textarea(attrs={'class': 'w-full p-4 rounded-2xl bg-white/10 border border-white/20 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-400 resize-vertical', 'rows': 4, 'placeholder': 'Bio / About me'}),
            'avatar': forms.FileInput(attrs={'class': 'w-full p-4 rounded-2xl bg-white/10 border border-white/20 text-white file:mr-4 file:py-3 file:px-6 file:rounded-xl file:border-0 file:bg-white/20 file:text-gray-700 hover:file:bg-white/30'}),
        }
