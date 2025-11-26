from abc import ABC, abstractmethod

# 1. 定義抽象介面（多型的核心）
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int) -> str:
        pass


# 2. CreditCardPayment（繼承 + override）
class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def pay(self, amount: int) -> str:
        return f"Pay {amount} using credit card {self.card_number}"


# 3. LinePayPayment（繼承 + override）
class LinePayPayment(PaymentMethod):
    def __init__(self, user_id: str):
        self.user_id = user_id

    def pay(self, amount: int) -> str:
        return f"Pay {amount} using LinePay user {self.user_id}"


# 4. Composition：PaymentProcessor "has-a" PaymentMethod
class PaymentProcessor:
    def __init__(self, method: PaymentMethod):
        self.method = method

    def process(self, amount: int) -> str:
        return self.method.pay(amount)


# 驗收測試
if __name__ == "__main__":
    p1 = PaymentProcessor(CreditCardPayment("1234-5678"))
    p2 = PaymentProcessor(LinePayPayment("U001"))

    print(p1.process(100))
    print(p2.process(200))
