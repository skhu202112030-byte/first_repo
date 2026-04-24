from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    # 필드 작성 부분
    content=forms.CharField(
        widget=forms.Textarea(
            attrs={
                'class':'work',
                'placeholder':'할 일을 입력하세요.',
                'rows':4,
                'cols':15
                }
            )
        )

    # meta 클래스 작성 부분
    class Meta:
        model = Todo
        fields = '__all__'