from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import user_passes_test
from .models import Message
import json


# Check if user is admin
def is_admin(user):
    return user.is_superuser


@csrf_exempt
def chat_page(request):
    messages = Message.objects.all().order_by('-created_at')[:50]
    return render(request, 'chat_app/chat.html', {'messages': messages})


@csrf_exempt
def send_message(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('message', '').strip()

            if text:
                msg = Message.objects.create(text=text)

                return JsonResponse({
                    'status': 'success',
                    'message': text,
                    'id': msg.id,
                    'time': msg.created_at.strftime('%H:%M'),
                    'created_at': msg.created_at.strftime('%H:%M')
                })
            else:
                return JsonResponse({'status': 'error', 'message': 'empty'})

        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'invalid json'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return JsonResponse({'status': 'error', 'message': 'Post only'})


@csrf_exempt
def delete_message(request, msg_id):
    if request.method == 'POST':
        msg = get_object_or_404(Message, id=msg_id)
        msg.delete()
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'})


@user_passes_test(is_admin)
def admin_panel(request):
    messages = Message.objects.all().order_by('-created_at')
    return render(request, 'chat_app/admin_panel.html', {'messages': messages})
