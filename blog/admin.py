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
    
    # This feature auto-fills the slug field based on the title field in real-time.
    prepopulated_fields = {'slug': ('title',)}
    
    # Organize the fields in the admin edit view for a better user experience.
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'author', 'tags')
        }),
        ('Content', {
            'fields': ('featured_image', 'content')
        }),
    )

