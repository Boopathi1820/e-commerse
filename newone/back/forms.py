from django.forms import ModelForm
from .models import *

class TeamForm (ModelForm):

    class Meta:

        model = TeamSheet
        fields = '__all__'
