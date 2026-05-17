from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin

from .models import Category, Post

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # 列表页显示的列
    list_display = ['name', 'slug']


@admin.register(Post)
class PostAdmin(SummernoteModelAdmin):
    # 列表显示的列
    list_display = ['title', 'summary', 'category', 'created_at', 'updated_at']

    # 右侧过滤栏：按分类和时间过滤
    list_filter = ['category', 'created_at']

    # 顶部搜索栏：按标题和摘要搜索
    search_fields = ['title', 'summary']

    # 发布时间的层级导航（年 → 月 → 日）
    date_hierarchy = 'created_at'

    # 每页显示 20 条记录
    list_per_page = 20

    summernote_fields = ['content']  # content 字段使用富文本编辑器