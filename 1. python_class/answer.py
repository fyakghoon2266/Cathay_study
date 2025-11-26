class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        # instance attributes
        self.owner = owner
        self.balance = float(balance)

    def deposit(self, amount: float) -> None:
        """存款：amount 必須 > 0"""
        if amount <= 0:
            raise ValueError("存款金額必須大於 0")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        """提款：amount 必須 > 0 且不可超過餘額"""
        if amount <= 0:
            raise ValueError("提款金額必須大於 0")
        if amount > self.balance:
            raise ValueError("餘額不足")
        self.balance -= amount

    def info(self) -> str:
        """回傳帳戶資訊字串"""
        return f"BankAccount(owner={self.owner}, balance={self.balance})"

    def __str__(self) -> str:
        """給 print() 用的字串"""
        return f"BankAccount(owner={self.owner}, balance={self.balance})"

    def __repr__(self) -> str:
        """給開發者 / debug 用的表示方式"""
        return f"BankAccount(owner={self.owner!r}, balance={self.balance!r})"


# 簡單測試
if __name__ == "__main__":
    acc = BankAccount("John", 1000)
    acc.deposit(200)
    acc.withdraw(50)

    print(acc.info())  # BankAccount(owner=John, balance=1150.0)
    print(acc)         # BankAccount(owner=John, balance=1150.0)
    print(repr(acc))   # BankAccount(owner='John', balance=1150.0)
