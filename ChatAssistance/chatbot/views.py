from django.shortcuts import render
from django.http import JsonResponse
import openai
import os
from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env file

openai.api_key = os.getenv("OPENAI_API_KEY")

def index(request):
    return render(request, 'chatbot/index.html')

from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def chat(request):
    if request.method == "POST":
        user_input = request.POST.get('message')
        response = openai.chat.completions.create(
            model="gpt-5-nano",
            messages=[{"role": "user", "content": user_input}]
        )
        reply = response.choices[0].message.content
        return JsonResponse({'reply': reply})
    return JsonResponse({'reply': 'Invalid request'})
