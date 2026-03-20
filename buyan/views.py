from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from .forms import MemberForm

# READ
def member_list(request):
    members = Member.objects.all()
    return render(request, 'gym/member_list.html', {'members': members})

# CREATE
def member_create(request):
    form = MemberForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('member_list')
    return render(request, 'gym/member_form.html', {'form': form})

# UPDATE
def member_update(request, id):
    member = get_object_or_404(Member, id=id)
    form = MemberForm(request.POST or None, instance=member)
    if form.is_valid():
        form.save()
        return redirect('member_list')
    return render(request, 'gym/member_form.html', {'form': form})

# DELETE
def member_delete(request, id):
    member = get_object_or_404(Member, id=id)
    member.delete()
    return redirect('member_list')