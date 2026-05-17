from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


# Create your models here.
class Category(models.Model):
    """文章分类"""
    name = models.CharField('分类名', max_length=50, unique=True)
    # slug 用于 URL 中的英文标识（如 /category/django/）
    slug = models.SlugField('URL 标识', max_length=50, unique=True)

    class Meta:
        verbose_name = '分类'
        verbose_name_plural = '分类'

    def __str__(self):
        return self.name


class Post(models.Model):
    """博客文章"""
    title = models.CharField('标题', max_length=200)
    slug = models.SlugField('URL 标识', max_length=200, unique=True)
    summary = models.TextField('摘要', blank=True)
    content = models.TextField('正文')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='分类',
        related_name='posts'
    )
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    # 收藏者
    favorites = models.ManyToManyField(
        User,
        related_name='favorites_posts',
        verbose_name='收藏者',
        blank=True
    )

    class Meta:
        verbose_name = '文章'
        verbose_name_plural = '文章'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        # reverse 根据路由名称和参数反查 URL
        return reverse('post_detail', kwargs={'pk': self.pk})
