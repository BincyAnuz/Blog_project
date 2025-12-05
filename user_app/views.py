from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from accounts.models import UserProfile, LoginTable
from user_app.models import BlogPost, Comment


# Create your views here.

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = LoginTable.objects.get(username=username, password=password)

            # store session
            request.session['username'] = user.username
            request.session['type'] = user.type

            if user.type == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('user_profile')

        except LoginTable.DoesNotExist:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/login.html')

def user_profile(request):
    username = request.session.get('username')

    if not username:
        return redirect('login')

    user_profile = LoginTable.objects.get(username=username)

    return render(request, 'user_templates/user_view.html', {'profile': user_profile})


def update_profile(request):
    username = request.session.get("username")

    if not username:
        return redirect("login")

    user = LoginTable.objects.get(username=username)

    if request.method == "POST":
        new_username = request.POST.get("username")
        if new_username and new_username != user.username:
            user.username = new_username

        user.firstname = request.POST.get("firstname")
        user.lastname = request.POST.get("lastname")
        user.email = request.POST.get("email")
        user.contact_number = request.POST.get("contact_number")

        if request.FILES.get("profile_pic"):
            user.profile_pic = request.FILES["profile_pic"]

        user.save()
        request.session["username"] = user.username

        messages.success(request, "Profile updated successfully!")
        return redirect("user_profile")

    return render(request, "user_templates/update_profile.html", {"profile": user})



def login_required(view_func):
    def wrapper(request, *args, **kwargs):
        if 'username' not in request.session:
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper

@login_required
def create_blog(request):
    user = LoginTable.objects.get(username=request.session['username'])

    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        image = request.FILES.get('image')

        BlogPost.objects.create(
            author=user,
            title=title,
            content=content,
            image=image
        )
        return redirect('my_blogs')

    return render(request, 'user_templates/create_blog.html')


@login_required
def my_blogs(request):
    user = get_object_or_404(LoginTable, username=request.session.get('username'))
    query = request.GET.get('q', '').strip()  # Get search term

    if query:
        post = BlogPost.objects.filter(author=user, title__icontains=query).first()
        if post:

            return redirect('blog_detail', post_id=post.id)


    posts_list = BlogPost.objects.filter(author=user).order_by('-created_at')
    paginator = Paginator(posts_list, 3)  # 3 posts per page
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    return render(request, 'user_templates/my_blogs.html', {
        'posts': posts,
        'query': query
    })

@login_required
def edit_blog(request, post_id):
    blog = BlogPost.objects.get(id=post_id)

    if request.method == 'POST':
        blog.title = request.POST['title']
        blog.content = request.POST['content']

        if 'image' in request.FILES:
            blog.image = request.FILES['image']

        blog.save()
        return redirect('my_blogs')

    return render(request, 'user_templates/edit_blog.html', {'blog': blog})

@login_required
def delete_blog(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)

    if post.author.username == request.session['username']:
        post.delete()

    return redirect('my_blogs')

def blog_detail(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    comments = post.comments.all().order_by('-created_at')

    if request.method == 'POST':
        content = request.POST.get('comment')
        user = LoginTable.objects.get(username=request.session['username'])
        Comment.objects.create(post=post, user=user, content=content)
        return redirect('blog_detail', post_id=post.id)

    return render(request, 'user_templates/blog_detail.html', {'post': post, 'comments': comments})

def add_comment(request, post_id):
    if request.method == 'POST':
        post = BlogPost.objects.get(id=post_id)
        user = UserProfile.objects.get(username=request.session['username'])
        content = request.POST.get('comment')
        Comment.objects.create(post=post, user=user, content=content)
    return redirect('my_blogs')




def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if request.session.get('username') != comment.user.username:
        return redirect('blog_detail', post_id=comment.post.id)

    if request.method == 'POST':
        new_content = request.POST.get('content', '').strip()
        if new_content == "":
            return render(request, 'user_templates/edit_comment.html', {
                'comment': comment,
                'error': "Comment cannot be empty."
            })

        comment.content = new_content
        comment.save()
        return redirect('blog_detail', post_id=comment.post.id)

    return render(request, 'user_templates/edit_comment.html', {'comment': comment})


def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    post_id = comment.post.id
    if request.session['username'] == comment.user.username:
        comment.delete()
    return redirect('blog_detail', post_id=post_id)

def search_blogs(request):
    query = request.GET.get('q')
    user = UserProfile.objects.get(username=request.session['username'])
    posts_list = BlogPost.objects.filter(author=user, title__icontains=query)

    paginator = Paginator(posts_list, 5)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    return render(request, 'user_templates/my_blogs.html', {'posts': posts, 'query': query})

def all_blogs(request):
    blogs = BlogPost.objects.all().select_related('author').order_by('-created_at')
    return render(request, 'user_templates/all_blogs.html', {'blogs': blogs})
