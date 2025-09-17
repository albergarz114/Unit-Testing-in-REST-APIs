from django.test import TestCase
from api.models import BlogPost, Product, Robot, Tool


class BlogPostModelTest(TestCase):
    def setUp(self):
        self.blogPost = BlogPost.objects.create(title="test2", content="testing content")

    def test_blogpost_creation(self):
        self.assertEqual(self.blogPost.title, "test2")
        self.assertEqual(self.blogPost.content, "testing content")
    
    def test_blogPost_str(self):
        self.assertEqual(str(self.blogPost), "test2")


class ProductModelTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Ammo", price=1250)
    
    def test_product_creation(self):
        self.assertEqual(self.product.name, "Ammo")
        self.assertEqual(self.product.price, 1250)
    
    def test_product_str(self):
        self.assertEqual(str(self.product), "Ammo")

    
class RobotModelTest(TestCase):
    def setUp(self):
        self.robot = Robot.objects.create(name="RDR45", material="Titanium")

    def test_robot_creation(self):
        self.assertEqual(self.robot.name, "RDR45")
        self.assertEqual(self.robot.material, "Titanium")
    
    def test_robot_str(self):
        self.assertEqual(str(self.robot), "RDR45")


class ToolModelTest(TestCase):
    def setUp(self):
        self.tool = Tool.objects.create(product="Vehicle", made="Volkswagen")
    
    def test_tool_creation(self):
        self.assertEqual(self.tool.product, "Vehicle")
        self.assertEqual(self.tool.made, "Volkswagen")
    
    def test_tool_str(self):
        self.assertEqual(str(self.tool), "Vehicle")
        