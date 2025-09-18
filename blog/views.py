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
    
    all_tags = Tag.objects.all()

    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        posts = posts.filter(tags__in=[tag])

    context = {
        'posts': posts,
        'tag': tag,
        'all_tags': all_tags
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, slug):
    """
    View to display a single post identified by its unique slug.
    """
    post = get_object_or_404(Post, slug=slug)
    
    # --- Start of New Code ---
    # Build absolute URIs for the OG tags
    absolute_post_url = request.build_absolute_uri(post.get_absolute_url())
    absolute_image_url = ''
    if post.featured_image:
        absolute_image_url = request.build_absolute_uri(post.featured_image.url)
    # --- End of New Code ---
        
    context = {
        'post': post,
        # --- Add the new URLs to the context ---
        'absolute_post_url': absolute_post_url,
        'absolute_image_url': absolute_image_url,
    }
    return render(request, 'blog/post_detail.html', context)