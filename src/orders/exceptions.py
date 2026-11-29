from rest_framework_gis.exceptions import ValidationError # Or a standard DRF/custom approach. Since I don't have specific context, I'll stick to standard Python/Django.
from rest_framework_gis.exceptions import APIException # No, let's use standard DRF exceptions if available or just define them.

class OrderException(Exception):
    pass

class InsufficientStockError(OrderException):
    pass

class PaymentFailedError(OrderException):
    pass

class CartEmptyError(OrderException):
    pass
