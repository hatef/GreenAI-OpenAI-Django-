from django.shortcuts import render
from django.http import HttpResponse, request, JsonResponse
from openai import OpenAI
from django.shortcuts import redirect
from datetime import datetime
import json
import os
from django.views.decorators.csrf import ensure_csrf_cookie
oai = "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"
client = OpenAI(api_key=oai)
# Create your views here.

def upload(request):
    if request.method == 'POST':
        file_name= handle_uploaded_file(request.FILES['file'], str(request.FILES['file']))
        return redirect("/api/generate/json/{0}".format(file_name))
    return HttpResponse("Failed")


            
def generate(request, filename):
    with open('upload/{0}'.format(filename)) as file:
        code  = file.read()

    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":"I am a sustainability expert who writes concisely"},
        {"role":"user","content":"analyze the following code from sustainability perspective as tabular, suggest improvements as tabular in html format and <link rel='stylesheet' href='/static/analysis/styles.css'>, use Sustainability Evaluation as title of the page in the header do not include the original code: {0}".format(code)}
    ],
    temperature=1
    )

    html = response.choices[0].message.content.replace("```html","").replace("```","")
    return HttpResponse(html)


def generate_api(request,filename):
    with open('upload/{0}'.format(filename)) as file:
        code  = file.read()

    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":"I am a sustainability expert who writes concisely"},
        {"role":"user","content":"analyze the following code from sustainability perspective from categories of energy efficiency, scalability, maintainability, and code smells that indicate technical dept in tabular html, suggest improvements in form of tabular html/use Sustainability Evaluation as title of the page in the header do not include the original code/add to header <link rel='stylesheet' href='/static/analysis/styles.css'>: {0}".format(code)}
    ],
    temperature=0.3
    )

    html = response.choices[0].message.content.replace("```html","").replace("```","")
    return HttpResponse(html)

def handle_uploaded_file(file, filename):
    if not os.path.exists('upload/'):
        os.mkdir('upload/')
    tsp = str(datetime.timestamp(datetime.now()))
    with open('upload/{0}-{1}'.format(tsp,filename), 'wb+') as destination:
        for chunk in file.chunks():
            destination.write(chunk)
    return '{0}-{1}'.format(tsp,filename)