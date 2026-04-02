from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def authorize_payment(self, amount):
        pass

    @abstractmethod
    def execute_payment(self, amount):
        pass

class CreditCardProcessor(PaymentProcessor):
    def authorize_payment(self,amount):
        print(f"Authorizing credit card payment of ${amount}.")
        
    def execute_payment(self, amount):
        print(f"Executing credit card payment of ${amount}.")

class PayPalProcessor(PaymentProcessor):
    def authorize_payment(self, amount):
        print(f"Authorizing PayPal payment of ${amount}.")
        
    def execute_payment(self, amount):
        print(f"Executing PayPal payment of ${amount}.")

def process_order(payment_processor, amount):
    payment_processor.authorize_payment(amount)
    payment_processor.execute_payment(amount)

credit_card_processor = CreditCardProcessor()
paypal_processor = PayPalProcessor()

process_order(credit_card_processor, 100)
process_order(paypal_processor, 150)
    