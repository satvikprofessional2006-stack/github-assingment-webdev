import json

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt

from .forms import RepositoryForm, SignUpForm
from .models import Repository


# ---------------------------------------------------------------- pages
def home(request):
    repos = list(Repository.objects.all().order_by('-stars'))
    # Build the 24 cells (4 rows x 6 columns) for the Featured Repositories checkerboard in Python
    layout = [
        (0, 'purple'), 'blank-subtle hover-green', 'blank-muted hover-purple', (1, 'purple'), (2, 'green'), 'blank-subtle hover-pink',
        'blank-subtle hover-purple', 'blank-muted hover-grad1', (3, 'green'), (4, 'pink'), 'blank-subtle hover-green', 'blank-muted hover-blue',
        'blank-muted hover-grad2', (5, 'pink'), (6, 'purple'), 'blank-subtle hover-pink', 'blank-muted hover-grad1', (7, 'purple'),
        (8, 'purple'), (9, 'green'), 'blank-subtle hover-blue', 'blank-muted hover-grad2 is-lit', (10, 'green'), (11, 'pink'),
    ]
    grid_cells = []
    for item in layout:
        if isinstance(item, tuple) and repos:
            idx, theme = item
            grid_cells.append({'is_repo': True, 'repo': repos[idx % len(repos)], 'theme': theme})
        else:
            cls = item if isinstance(item, str) else 'blank-subtle hover-green'
            grid_cells.append({'is_repo': False, 'css_class': cls})

    context = {
        'repo_count': Repository.objects.count(),
        'user_count': User.objects.count(),
        'star_count': sum(r.stars for r in repos),
        'latest': Repository.objects.order_by('-updated_at')[:4],
        'grid_cells': grid_cells,
    }
    return render(request, 'website/home.html', context)


def repo_list(request):
    repos = Repository.objects.all().order_by('-stars')
    query = request.GET.get('q', '')
    language = request.GET.get('language', '')
    if query:
        repos = repos.filter(name__icontains=query)
    if language:
        repos = repos.filter(language=language)
    context = {'repos': repos, 'query': query, 'language': language}
    return render(request, 'website/repo_list.html', context)


def repo_detail(request, repo_id):
    repo = get_object_or_404(Repository, id=repo_id)
    # sample file list (a real site would read these from git)
    files = [
        ('src', 'folder', 'Restructure source folder'),
        ('tests', 'folder', 'Add unit tests'),
        ('.gitignore', 'file', 'Initial commit'),
        ('LICENSE', 'file', 'Add license'),
        ('README.md', 'file', 'Update readme'),
    ]
    return render(request, 'website/repo_detail.html', {'repo': repo, 'files': files})


def profile(request, username):
    owner = get_object_or_404(User, username=username)
    repos = list(Repository.objects.filter(owner=owner).order_by('-stars'))
    popular = repos[:4]
    total_stars = sum(r.stars for r in repos)
    context = {
        'owner': owner,
        'repos': repos,
        'popular': popular,
        'total_stars': total_stars,
    }
    return render(request, 'website/profile.html', context)


def about(request):
    return render(request, 'website/about.html')


def contact(request):
    return render(request, 'website/contact.html')


def help_page(request):
    return render(request, 'website/help.html')


# ---------------------------------------------------------------- CRUD
@login_required
def repo_create(request):
    if request.method == 'POST':
        form = RepositoryForm(request.POST)
        if form.is_valid():
            repo = form.save(commit=False)
            repo.owner = request.user
            repo.save()
            messages.success(request, 'Repository created.')
            return redirect('repo_detail', repo_id=repo.id)
    else:
        form = RepositoryForm()
    return render(request, 'website/repo_form.html', {'form': form, 'title': 'Create a new repository'})


@login_required
def repo_update(request, repo_id):
    repo = get_object_or_404(Repository, id=repo_id, owner=request.user)
    form = RepositoryForm(request.POST or None, instance=repo)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Repository updated.')
        return redirect('repo_detail', repo_id=repo.id)
    return render(request, 'website/repo_form.html', {'form': form, 'title': 'Edit repository'})


@login_required
def repo_delete(request, repo_id):
    repo = get_object_or_404(Repository, id=repo_id, owner=request.user)
    if request.method == 'POST':
        repo.delete()
        messages.success(request, 'Repository deleted.')
        return redirect('profile', username=request.user.username)
    return render(request, 'website/repo_confirm_delete.html', {'repo': repo})


# ---------------------------------------------------------------- authentication
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created. Welcome!')
            return redirect('profile', username=user.username)
    else:
        # the email typed on the home page is passed in the URL
        form = SignUpForm(initial={'email': request.GET.get('email', '')})
    return render(request, 'website/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('profile', username=form.get_user().username)
    else:
        form = AuthenticationForm()
    return render(request, 'website/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been signed out.')
    return redirect('home')


# ---------------------------------------------------------------- REST API
def repo_to_dict(repo):
    return {
        'id': repo.id,
        'owner': repo.owner.username,
        'name': repo.name,
        'description': repo.description,
        'language': repo.language,
        'stars': repo.stars,
        'forks': repo.forks,
    }


@csrf_exempt
def api_repos(request):
    """GET  /api/repos/  -> list all repositories
       POST /api/repos/  -> create a repository (JSON body, user must be logged in)"""
    if request.method == 'GET':
        data = [repo_to_dict(r) for r in Repository.objects.all().order_by('-stars')]
        return JsonResponse(data, safe=False)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'Login required'}, status=401)
        body = json.loads(request.body)
        if not body.get('name'):
            return JsonResponse({'error': 'name is required'}, status=400)
        repo = Repository.objects.create(
            owner=request.user,
            name=body['name'],
            description=body.get('description', ''),
            language=body.get('language', 'Python'),
        )
        return JsonResponse(repo_to_dict(repo), status=201)

    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def api_repo_delete(request, repo_id):
    """DELETE /api/repos/<id>/ -> delete your own repository"""
    if request.method != 'DELETE':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Login required'}, status=401)
    repo = get_object_or_404(Repository, id=repo_id, owner=request.user)
    repo.delete()
    return JsonResponse({'deleted': repo_id})
