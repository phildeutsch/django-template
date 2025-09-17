from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

def landing(request):
    return render(request, 'landing.html', context={})

def terms(request):
    return render(request, 'terms.html', context={})

def privacy(request):
    return render(request, 'privacy.html', context={})

def about_us(request):
    return render(request, 'about_us.html', context={})

@login_required
def delete_account(request):
    """
    Deletes the user account and logs the user out.
    """
    user = request.user
    user.delete()
    return redirect('/')