from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SignUpForm
from .models import Repository


def home(request):
    repos = list(Repository.objects.all().order_by('-stars'))
    layout = [
        'purple', 'blank-subtle hover-green', 'blank-muted hover-purple', 'purple', 'green', 'blank-subtle hover-pink',
        'blank-subtle hover-purple', 'blank-muted hover-grad1', 'green', 'pink', 'blank-subtle hover-green', 'blank-muted hover-blue',
        'blank-muted hover-grad2', 'pink', 'purple', 'blank-subtle hover-pink', 'blank-muted hover-grad1', 'purple',
        'purple', 'green', 'blank-subtle hover-blue', 'blank-muted hover-grad2', 'green', 'pink',
    ]

    grid_cells = []
    index = 0
    for item in layout:
        if item in ['purple', 'green', 'pink'] and len(repos) > 0:
            grid_cells.append({
                'is_repo': True,
                'repo': repos[index],
                'theme': item,
            })
            index = index + 1
            if index == len(repos):
                index = 0
        else:
            grid_cells.append({
                'is_repo': False,
                'css_class': item,
            })

    context = {
        'repo_count': Repository.objects.count(),
        'latest': Repository.objects.order_by('-updated_at')[:4],
        'grid_cells': grid_cells,
    }
    return render(request, 'website/home.html', context)


def profile(request, username):
    owner = get_object_or_404(User, username=username)
    repos = Repository.objects.filter(owner=owner).order_by('-stars')
    popular = repos[:6]

    active_cells = {38: 4, 66: 3, 121: 3, 145: 2, 210: 3, 289: 2, 341: 3}
    contrib_cells = []
    for i in range(364):
        if i in active_cells:
            contrib_cells.append(active_cells[i])
        else:
            contrib_cells.append(0)

    context = {
        'owner': owner,
        'repos': repos,
        'popular': popular,
        'contrib_cells': contrib_cells,
    }
    return render(request, 'website/profile.html', context)


def repo_list(request, username=None):
    if not username:
        username = request.GET.get('user')

    if username:
        owner = get_object_or_404(User, username=username)
        user_repos = Repository.objects.filter(owner=owner)
    elif request.user.is_authenticated:
        owner = request.user
        user_repos = Repository.objects.filter(owner=owner)
    else:
        owner = User.objects.filter(username='avni').first()
        if owner:
            user_repos = Repository.objects.filter(owner=owner)
        else:
            user_repos = Repository.objects.all()

    repos = user_repos.order_by('-updated_at')
    query = request.GET.get('q', '')
    language = request.GET.get('language', '')
    sort = request.GET.get('sort', 'updated')

    if query:
        repos = repos.filter(name__icontains=query)
    if language:
        repos = repos.filter(language=language)
    if sort == 'name':
        repos = repos.order_by('name')
    elif sort == 'stars':
        repos = repos.order_by('-stars')

    context = {
        'owner': owner,
        'repos': repos,
        'total_count': user_repos.count(),
        'query': query,
        'language': language,
        'sort': sort,
    }
    return render(request, 'website/repo_list.html', context)


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created. Welcome!')
            return redirect('profile', username=user.username)
    else:
        email = request.GET.get('email', '')
        form = SignUpForm(initial={'email': email})
    return render(request, 'website/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('profile', username=user.username)
    else:
        form = AuthenticationForm()
    return render(request, 'website/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been signed out.')
    return redirect('home')
