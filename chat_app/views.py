from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message
import json


def chat_page(request):
    messages = Message.objects.all()[:20]
    return render(request, 'chat_app/chat.html', {'messages': messages})


@csrf_exempt
def send_message(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            message_text = data.get('message', '').strip()

            if message_text:
                message = Message.objects.create(text=message_text)

                return JsonResponse({
                    'status': 'success',
                    'message': message_text,
                    'id': message.id,
                    'created_at': message.created_at.strftime('%Y-%m-%d %H:%M:%S')
                })
            else:
                return JsonResponse({'status': 'error', 'message': 'empty'})

        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'invalid data'})

    return JsonResponse({'status': 'error', 'message': 'Invalid request'})
