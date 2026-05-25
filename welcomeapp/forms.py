from django import forms
from .models import BlogPost

class BlogForm(forms.ModelForm):
   class Meta:
       model = BlogPost
       fields = ['title', 'content', 'is_published', 'image']
       widgets = {
           'title': forms.TextInput(attrs={
               'class': 'mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm'
               }),
           'content': forms.Textarea(attrs={
               'class': 'mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm h-32'
               }),
           'is_published': forms.CheckboxInput(attrs={
               'class': 'h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500'
           }),
           'image': forms.FileInput(attrs={
               'class': 'mt-1 block w-full text-sm text-gray-900 border border-gray-300 rounded-md cursor-pointer bg-gray-50 focus:outline-none',
               'accept': 'image/*'
           }),
       }
