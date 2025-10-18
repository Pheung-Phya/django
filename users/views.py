from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, redirect, get_object_or_404
from .models import User


# List all users
def user_list(request):
    users = User.objects.all()
    return render(request, 'users/user_list.html', {'users': users,})


# create user
def user_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        User.objects.create(name=name, email=email, age=age)
        return redirect('user_list')
    return render(request, 'users/user_form.html')


# Update user
def user_update(request, id):
    user = get_object_or_404(User, id=id)
    if request.method == "POST":
        user.name = request.POST['name']
        user.email = request.POST['email']
        user.age = request.POST['age']
        user.save()
        return redirect('user_list')
    return render(request, 'users/user_form.html', {'user': user})


# delete user
def user_delete(request, id):
    user = get_object_or_404(User, id=id)
    user.delete()
    return redirect('user_list')




