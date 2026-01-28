from django import forms
from .models import Route, Airport

class RouteForm(forms.ModelForm):
    #Form for adding airport routes
    source_code = forms.CharField(max_length=3, label="Source Airport Code")
    destination_code = forms.CharField(max_length=3, label="Destination Airport Code")
    
    class Meta:
        model = Route
        fields = ['source_code', 'destination_code', 'position', 'duration']
        widgets = {
            'position': forms.Select(choices=Route.POSITION_CHOICES),
            'duration': forms.NumberInput(attrs={'min': 1, 'class': 'form-control'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        source_code = cleaned_data.get('source_code', '').upper()
        dest_code = cleaned_data.get('destination_code', '').upper()
        
        if source_code == dest_code:
            raise forms.ValidationError("Source and destination airports cannot be the same")
        
        return cleaned_data
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        
        # Get or create airports
        source_code = self.cleaned_data['source_code'].upper()
        dest_code = self.cleaned_data['destination_code'].upper()
        
        source_airport, _ = Airport.objects.get_or_create(
            code=source_code,
            defaults={'name': f'Airport {source_code}'}
        )
        dest_airport, _ = Airport.objects.get_or_create(
            code=dest_code,
            defaults={'name': f'Airport {dest_code}'}
        )
        
        instance.source = source_airport
        instance.destination = dest_airport
        
        if commit:
            instance.save()
        
        return instance

class SearchNthForm(forms.Form):
    #Form for searching Nth node
    N = forms.IntegerField(
        label="N Value",
        min_value=1,
        initial=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    position = forms.ChoiceField(
        label="Position",
        choices=[('', 'All')] + Route.POSITION_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    source_airport = forms.CharField(
        label="Source Airport (Optional)",
        max_length=3,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )