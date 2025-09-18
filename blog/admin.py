from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """
    Customizes the display and behavior of the Post model in the Django admin.
    """
    list_display = ('title', 'author', 'created_at', 'updated_at')
    search_fields = ('title', 'content')
    list_filter = ('author', 'created_at', 'tags')
    
    prepopulated_fields = {'slug': ('title',)}
    
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'author', 'tags')
        }),
        ('Content', {
            'fields': ('featured_image', 'content')
        }),
        # Add a new section for SEO
        ('SEO & Metadata', {
            'classes': ('collapse',), # This makes the section collapsible
            'fields': ('meta_description',)
        }),
    )

