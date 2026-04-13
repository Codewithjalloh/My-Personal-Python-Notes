"""
Abstraction — Hiding “how” behind a simple “what”: abstract base classes can declare methods that subclasses must implement, so you program to an interface, not concrete details.
"""

# Abstraction — base class defines interface, subclasses implement it
from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self):
        pass


class CreditCardPayment(Payment):
    def process_payment(self):
        # Code to process Credit Card payment
        pass


class StripePayment(Payment):
    def process_payment(self):
        # Code to process Stripe payment
        pass


class PayPalPayment(Payment):
    def process_payment(self):
        # Code to process PayPal payment
        pass
