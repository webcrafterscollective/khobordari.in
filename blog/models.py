from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse

# Third-party imports
from ckeditor.fields import RichTextField
from taggit.managers import TaggableManager

class Post(models.Model):
    """
    Represents a single blog post or magazine article.
    """
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
    
    # New field for SEO and OG tags
    meta_description = models.TextField(max_length=160, blank=True, null=True, help_text="A concise summary for SEO and social sharing (around 155-160 characters).")

    # The main content of the article, using the rich text editor.
    content = RichTextField()
    # New field for the article's main image.
    featured_image = models.ImageField(upload_to='post_featured_images/', null=True, blank=True, help_text="This image will be shown on the post list and at the top of the article.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    tags = TaggableManager()

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

