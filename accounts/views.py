from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
import json

def register_view(request):
    if request.method == 'POST':
        # Check if the request is JSON (AJAX) or traditional form
        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.content_type == 'application/json':
            try:
                data = json.loads(request.body)
            except json.JSONDecodeError:
                return JsonResponse({'success': False, 'error': 'Invalid request data.'}, status=400)
            
            username = data.get('username', '').strip()
            email = data.get('email', '').strip()
            password = data.get('password', '')
            confirm_password = data.get('confirm_password', '')
            is_ajax = True
        else:
            username = request.POST.get('username', '').strip()
            email = request.POST.get('email', '').strip()
            password = request.POST.get('password', '')
            confirm_password = request.POST.get('confirm_password', '')
            is_ajax = False

        # Validation
        error_msg = None
        if not username:
            error_msg = 'Username is required.'
        elif not email:
            error_msg = 'Email is required.'
        elif not password:
            error_msg = 'Password is required.'
        elif password != confirm_password:
            error_msg = 'Passwords do not match.'
        elif len(password) < 6:
            error_msg = 'Password must be at least 6 characters long.'
        elif User.objects.filter(username=username).exists():
            error_msg = 'Username is already taken.'
        elif User.objects.filter(email=email).exists():
            error_msg = 'Email is already registered.'

        if error_msg:
            if is_ajax:
                return JsonResponse({'success': False, 'error': error_msg})
            else:
                messages.error(request, error_msg)
                return render(request, 'accounts/register.html', {
                    'username': username,
                    'email': email
                })

        try:
            # Create user
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            
            success_msg = f'Account successfully created for {username}!'
            if is_ajax:
                return JsonResponse({
                    'success': True,
                    'message': success_msg,
                    'username': username,
                    'email': email
                })
            else:
                messages.success(request, success_msg)
                return render(request, 'accounts/register.html', {'success_registered': True})
        except Exception as e:
            error_msg = f'An error occurred: {str(e)}'
            if is_ajax:
                return JsonResponse({'success': False, 'error': error_msg})
            else:
                messages.error(request, error_msg)
                return render(request, 'accounts/register.html', {
                    'username': username,
                    'email': email
                })

    # GET request
    return render(request, 'accounts/register.html')

