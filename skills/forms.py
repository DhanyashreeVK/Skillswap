from django import forms
from .models import Skill

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        exclude = ['creator']  # creator will be set in the view
        labels = {
            'title': 'Skill Title',
            'description': 'Skill Description',
            'category': 'Category',
            'image': 'Upload Image',
            'video': 'Upload Video',
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter skill title', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'placeholder': 'Describe your skill', 'class': 'form-control', 'rows':4}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'video': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }

    # Optional: clean video field to allow only mp4
    def clean_video(self):
        video = self.cleaned_data.get('video', False)
        if video:
            if not video.name.endswith('.mp4'):
                raise forms.ValidationError("Only .mp4 videos are allowed.")
            if video.size > 50*1024*1024:  # 50MB limit
                raise
