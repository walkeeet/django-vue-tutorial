from django.db import models
from django.utils import timezone

from django.contrib.auth.models import User

from markdown import Markdown
import re


class Tag(models.Model):
    """文章标签"""
    text = models.CharField(max_length=30)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return self.text


class Category(models.Model):
    """文章分类"""
    title = models.CharField(max_length=100)
    created = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title


class Avatar(models.Model):
    content = models.ImageField(upload_to='avatar/%Y%m%d')


class Article(models.Model):
    """博客文章 model"""
    author = models.ForeignKey(
        User,
        null=True,
        on_delete=models.CASCADE,
        related_name='articles'
    )
    # 分类
    category = models.ForeignKey(
        Category,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='articles'
    )
    # 标签
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='articles'
    )
    # 标题图
    avatar = models.ForeignKey(
        Avatar,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='article'
    )
    # 标题
    title = models.CharField(max_length=100)
    # 正文
    body = models.TextField()
    # 创建时间
    created = models.DateTimeField(default=timezone.now)
    # 更新时间
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title

    def get_md(self):
        md = Markdown(
            extensions=[
                'markdown.extensions.extra',
                'markdown.extensions.codehilite',
                'markdown.extensions.toc',
            ]
        )
        md_body = md.convert(self.body)
        return md_body, md.toc

    def get_toc_data(self):
        lines = self.body.split('\n')
        toc = []
        h2_items = []
        
        for line in lines:
            h2_match = re.match(r'^##\s+(.+)$', line)
            h3_match = re.match(r'^###\s+(.+)$', line)
            
            if h2_match:
                title = h2_match.group(1).strip()
                anchor = re.sub(r'[^\w\u4e00-\u9fa5\s-]', '', title)
                anchor = re.sub(r'\s+', '-', anchor)
                h2_item = {
                    'level': 2,
                    'title': title,
                    'anchor': anchor,
                    'children': []
                }
                h2_items.append(h2_item)
                toc.append(h2_item)
            elif h3_match and h2_items:
                title = h3_match.group(1).strip()
                anchor = re.sub(r'[^\w\u4e00-\u9fa5\s-]', '', title)
                anchor = re.sub(r'\s+', '-', anchor)
                h3_item = {
                    'level': 3,
                    'title': title,
                    'anchor': anchor
                }
                h2_items[-1]['children'].append(h3_item)
        
        return toc
