from django.shortcuts import render, redirect
from django.views.generic.base import TemplateView
from django.urls import reverse
from django.views import View
from django.views.generic import DetailView, ListView
from django.http import HttpResponseForbidden, HttpResponseRedirect
import requests
import os
from dotenv import load_dotenv
load_dotenv()
# Create your views here.


access_token = os.getenv("API_KEY")

def shorten_url(url):
    bitly_url = 'https://api-ssl.bitly.com/v4/shorten'
    headers = {"Authorization": f"Bearer {access_token}", }
    data = {"long_url": url}
    response = requests.post(bitly_url, headers=headers, json=data)
    
    if response.status_code == 200:
        return response.json()["link"]
    
    else:
        return "Error converting url"
    
# class resultView(TemplateView):
#     template_name = "result.html"


class indexView(TemplateView):
    template_name = "index.html"
    
    def post(self, request, *args, **kwargs):
        url = request.POST.get("shorturl")  
        short_url = shorten_url(url)
        return render(request, "result.html", {"url": short_url})
        
