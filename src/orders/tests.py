from django.test import TestCase
from .models import Cart, CartItem, Order, OrderLogistics
from .services import add_item_to_cart, get_cart_summary, create_order_from_cart
from src.products.models import ProductVariation
from decimal import Decimal
from django.contrib.auth.models import User

class OrderTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', email='test@example.com')
        self.cart = Cart.objects.create(session_token='test_session', status='active', user=self.user)
        self.variation = ProductVariation.objects.create(
            product_id=1,
            title='Test Product',
            base_price=Decimal('100.00'),
            price_modifier=Decimal('10.00')
        )

    def test_add_item_to_cart(self):
        add_item_to_cart(self.cart.id, {'variation_id': self.variation.id, 'quantity': 2})
        cart_item = CartItem.objects.get(cart=self.cart, variation=self.variation)
        self.assertEqual(cart_item.quantity, 2)

    def test_get_cart_summary(self):
        add_item_to_cart(self.cart.id, {'variation_id': self.variation.id, 'quantity': 2})
        summary = get_cart_summary(self.cart.id)
        self.assertEqual(summary.total_items, 2)
        self.assertEqual(summary.total_price, Decimal('220.00')) # (100+10) * 2
        self.assertEqual(summary.tax_amount, Decimal('22.00')) # 10% of 220
        self.assertEqual(summary.final_amount, Decimal('242.00'))

    def test_create_order_from_cart(self):
        add_item_to_cart(self.cart.id, {'variation_id': self.variation.id, 'quantity': 1})
        order = create_order_from_cart(self.cart.id, self.user.id)
        self.assertEqual(order.user, self.user)
        self.assertEqual(order.status, 'pending')
        self.assertIsNotNone(order.cart)
