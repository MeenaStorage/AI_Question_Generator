from django.shortcuts import redirect, render


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        if username:
            request.session['demo_user'] = username
            return redirect('dashboard')
    return render(request, 'login.html')


def dashboard_view(request):
    username = request.session.get('demo_user', 'Guest')
    return render(request, 'dashboard.html', {'username': username})
