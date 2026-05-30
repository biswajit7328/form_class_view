from django.shortcuts import render
from django.views.generic import FormView
from django.http import HttpResponse
from app.forms import *

class insertbyFV(FormView):
    form_class=SchoolMF
    template_name='insertbyFV.html'

    def form_valid(self,form):
        form.save()
        return HttpResponse('Data is saved')
