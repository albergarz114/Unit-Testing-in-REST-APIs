from django.urls import path
from .views import get_blogs, blog_detail, get_products, product_detail, get_robots, robot_detail, get_tools, tool_detail

urlpatterns = [
    path('blogs/', get_blogs, name='get_blogs'),
    # path('blogs/', create_blog, name='create_blog'),
    path('blogs/<int:pk>/', blog_detail, name='blog_detail'),
    path('products/', get_products, name='get_products'),
    path('products/<int:pk>/', product_detail, name='product_detail'),
    path('robots/', get_robots, name='get_robots'),
    path('robots/<int:pk>/', robot_detail, name='robot_detail'),
    path('tools/', get_tools, name='get_tools'),
    path('tools/<int:pk>/', tool_detail, name='tool_detail'),
]