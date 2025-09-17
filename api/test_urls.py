from django.test import SimpleTestCase
from django.urls import reverse, resolve
from api.views import get_blogs, blog_detail, get_products, product_detail, get_robots, robot_detail, get_tools, tool_detail

class TestUrls(SimpleTestCase):
    #Blogs
    def test_get_blogs_resolves(self):
        url = reverse('get_blogs')
        self.assertEqual(resolve(url).func, get_blogs)


    def test_blog_detail_resolves(self):
        url = reverse('blog_detail', args=[1])
        self.assertEqual(resolve(url).func, blog_detail)

    #Products
    def test_get_products_resolves(self):
        url = reverse('get_products')
        self.assertEqual(resolve(url).func, get_products)

    

    def test_product_detail_resolves(self):
        url = reverse('product_detail', args=[1])
        self.assertEqual(resolve(url).func, product_detail)

    # Robots
    def test_get_robot_resolves(self):
        url = reverse('get_robots')
        self.assertEqual(resolve(url).func, get_robots)


    def test_robot_detail_resolves(self):
        url = reverse('robot_detail', args=[1])
        self.assertEqual(resolve(url).func, robot_detail)


    # Tools
    def test_get_tools_resolves(self):
        url = reverse('get_tools')
        self.assertEqual(resolve(url).func, get_tools)


    def test_tool_detail_resolves(self):
        url = reverse('tool_detail', args=[1])
        self.assertEqual(resolve(url).func, tool_detail)