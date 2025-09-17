from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils.translation import gettext_lazy as _

from userprofile.forms import FlagsForm, BasicInfoForm

@login_required()
def profile_overview(request):
    """
    Profile overview (settings) page.
    """
    if request.POST:
        flags_form = FlagsForm(request.POST, instance=request.user.userprofile)
        if flags_form.is_valid():
            flags_form.save()
            return redirect('profile_overview')

    flags_form = FlagsForm(instance=request.user.userprofile)
    context = {'flags_form': flags_form}
    return render(request, 'profile/profile_overview.html', context)


@login_required()
def edit_basic_info(request):
    """
    Edit basic info (Name, Address etc.) page. Uses the modular edit_profile_template
    """
    user_profile = request.user.profile
    if request.method == "POST":
        form = BasicInfoForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            user_profile = form.save()
            update_user(request.user.id)
            return redirect('profile_overview')
    else:
        form = BasicInfoForm(instance=user_profile)
    return render(request, 'profile/edit_profile.html',
                  {'form': form, 'user_profile': user_profile, 'page_title': _('Edit Basic Info')})

