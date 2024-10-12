from django.shortcuts import render
from django.http import HttpResponse, request
from openai import OpenAI
from django.views.decorators.csrf import ensure_csrf_cookie
oai = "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"
client = OpenAI(api_key=oai)
# Create your views here.
@ensure_csrf_cookie
def upload(request):
    pass

def generate(request):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"I am a sustainability expert who writes concisely"},
            {"role":"user","content":"generate sample product backlog items as only html ul list "}
        ],
        temperature=1
    )
    return HttpResponse(response.choices[0].message.content)