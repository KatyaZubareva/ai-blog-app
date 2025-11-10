import os
from django.conf import settings
from django.shortcuts import render
from django.views.generic import View
from django.http import HttpResponse

def index(request):
    index_file = os.path.join(settings.REACT_APP_DIR, "index.html")
    with open(index_file, encoding='utf-8') as f:
        return HttpResponse(f.read())
