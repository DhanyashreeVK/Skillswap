from django.contrib import admin
from .models import Skill, Profile, Like, Comment

# ----------------------
# Inline for comments
# ----------------------
class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('user', 'content', 'created_at')
    can_delete = False


# ----------------------
# Skill Admin
# ----------------------
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('title', 'creator', 'category', 'created_at', 'total_likes', 'total_comments')
    list_filter = ('category', 'creator', 'created_at')
    search_fields = ('title', 'description', 'creator__username')
    readonly_fields = ('created_at',)
    inlines = [CommentInline]

    # Show likes count
    def total_likes(self, obj):
        return obj.likes.count()
    total_likes.short_description = 'Likes'

    # Show comments count
    def total_comments(self, obj):
        return obj.comments.count()
    total_comments.short_description = 'Comments'


# ----------------------
# Profile Admin
# ----------------------
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'points')
    search_fields = ('user__username',)


# ----------------------
# Like Admin
# ----------------------
@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'skill')
    search_fields = ('user__username', 'skill__title')


# ----------------------
# Comment Admin
# ----------------------
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'skill', 'created_at', 'short_content')
    search_fields = ('user__username', 'skill__title', 'content')
    list_filter = ('created_at',)

    def short_content(self, obj):
        return (obj.content[:50] + '...') if len(obj.content) > 50 else obj.content
    short_content.short_description = 'Content'
