from django.shortcuts import render, get_object_or_404
from .models import Post
from taggit.models import Tag

def post_list(request, tag_slug=None):
    """
    View to display a list of all posts.
    Can be optionally filtered by a tag.
    """
    posts = Post.objects.all()
    tag = None
    
    # This fetches all tags that are currently in use.
    all_tags = Tag.objects.all()

    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        posts = posts.filter(tags__in=[tag])

    context = {
        'posts': posts,
        'tag': tag,
        'all_tags': all_tags # Pass all tags to the template
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, slug):
    """
    View to display a single post identified by its unique slug.
    """
    # get_object_or_404 is a handy shortcut to get an object or raise a 404 error if not found.
    post = get_object_or_404(Post, slug=slug)
    context = {
        'post': post,
    }
    return render(request, 'blog/post_detail.html', context)

