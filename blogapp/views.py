from functools import wraps
from django.shortcuts import render, get_object_or_404, redirect
from accounts.models import LoginTable, UserProfile
from user_app.models import BlogPost


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        print("SESSION:", request.session.items())
        if request.session.get('username') and request.session.get('type') == 'admin':
            return view_func(request, *args, **kwargs)
        return redirect('login')
    return wrapper

@admin_required
def admin_dashboard(request):
    return render(request, 'admin_templates/admin_dashboard.html')

@admin_required
def admin_user_list(request):
    users = LoginTable.objects.filter(type='user')
    return render(request, 'admin_templates/admin_user_list.html', {'users': users})

@admin_required
def admin_blog_list(request):
    blogs = BlogPost.objects.all()
    return render(request, 'admin_templates/admin_blog_list.html', {'blogs': blogs})

@admin_required
def block_user(request, user_id):
    user = get_object_or_404(LoginTable, id=user_id)

    user.is_blocked = not user.is_blocked
    user.save()

    return redirect('admin_user_list')



@admin_required
def delete_user(request, user_id):
    user = get_object_or_404(LoginTable, id=user_id)

    UserProfile.objects.filter(username=user.username).delete()

    user.delete()
    return redirect('admin_user_list')


@admin_required
def delete_post(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    post.delete()
    return redirect('admin_blog_list')
