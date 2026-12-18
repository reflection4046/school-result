from django import forms
from django.utils.translation import gettext_lazy as _
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        labels = {
            'name': _('নাম'),
            'roll': _('রোল'),
            'bangla_s1': _('বাংলা - সেম ১'),
            'bangla_s2': _('বাংলা - সেম ২'),
            'bangla_s3': _('বাংলা - সেম ৩'),
            'bangla_s4': _('বাংলা - সেম ৪'),
            'english_s1': _('ইংরেজি - সেম ১'),
            'english_s2': _('ইংরেজি - সেম ২'),
            'english_s3': _('ইংরেজি - সেম ৩'),
            'english_s4': _('ইংরেজি - সেম ৪'),
            'math_s1': _('গণিত - সেম ১'),
            'math_s2': _('গণিত - সেম ২'),
            'math_s3': _('গণিত - সেম ৩'),
            'math_s4': _('গণিত - সেম ৪'),
            'environment_s1': _('পরিবেশ - সেম ১'),
            'environment_s2': _('পরিবেশ - সেম ২'),
            'environment_s3': _('পরিবেশ - সেম ৩'),
            'environment_s4': _('পরিবেশ - সেম ৪'),
            'bangla_hand_s1': _('বাংলা হাতের লিখা - সেম ১'),
            'bangla_hand_s2': _('বাংলা হাতের লিখা - সেম ২'),
            'bangla_hand_s3': _('বাংলা হাতের লিখা - সেম ৩'),
            'bangla_hand_s4': _('বাংলা হাতের লিখা - সেম ৪'),
            'english_hand_s1': _('ইংরেজি হাতের লিখা - সেম ১'),
            'english_hand_s2': _('ইংরেজি হাতের লিখা - সেম ২'),
            'english_hand_s3': _('ইংরেজি হাতের লিখা - সেম ৩'),
            'english_hand_s4': _('ইংরেজি হাতের লিখা - সেম ৪'),
            'bangla_oral_s1': _('বাংলা মৌখিক - সেম ১'),
            'bangla_oral_s2': _('বাংলা মৌখিক - সেম ২'),
            'bangla_oral_s3': _('বাংলা মৌখিক - সেম ৩'),
            'bangla_oral_s4': _('বাংলা মৌখিক - সেম ৪'),
            'english_oral_s1': _('ইংরেজি মৌখিক - সেম ১'),
            'english_oral_s2': _('ইংরেজি মৌখিক - সেম ২'),
            'english_oral_s3': _('ইংরেজি মৌখিক - সেম ৩'),
            'english_oral_s4': _('ইংরেজি মৌখিক - সেম ৪'),
            'drawing_s1': _('ড্রাইং - সেম ১'),
            'drawing_s2': _('ড্রাইং - সেম ২'),
            'drawing_s3': _('ড্রাইং - সেম ৩'),
            'drawing_s4': _('ড্রাইং - সেম ৪'),
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'roll': forms.TextInput(attrs={'class': 'form-control'}),
            # bangla
            'bangla_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # english
            'english_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # math
            'math_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'math_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'math_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'math_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # environment
            'environment_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'environment_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'environment_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'environment_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # bangla hand
            'bangla_hand_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_hand_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_hand_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_hand_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # english hand
            'english_hand_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_hand_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_hand_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_hand_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # bangla oral
            'bangla_oral_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_oral_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_oral_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'bangla_oral_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # english oral
            'english_oral_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_oral_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_oral_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'english_oral_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            # drawing
            'drawing_s1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'drawing_s2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'drawing_s3': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'drawing_s4': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
        }

    def clean(self):
        cleaned = super().clean()
        # validate all semester numeric fields are between 0 and 100 when provided
        err_msg = _('অনুগ্রহ করে ০ থেকে ১০০ পর্যন্ত একটি পূর্ণসংখ্যা দিন।')
        for fname, val in list(cleaned.items()):
            if fname.endswith(('_s1', '_s2', '_s3', '_s4')):
                if val is None:
                    continue
                try:
                    iv = int(val)
                except (TypeError, ValueError):
                    self.add_error(fname, err_msg)
                    continue
                if iv < 0 or iv > 100:
                    self.add_error(fname, err_msg)
        return cleaned
