# 第 2 堂：OOP 核心觀念與技巧（封裝 / 繼承 / 多型 / 組合 / property / classmethod）

> 對象：已完成第 1 堂、對 class 基本概念已熟悉的新進工程師  
> 時長：約 60 分鐘（講解 30 分 + 實作 30 分）

---

## 🎯 本堂課目標

上完這一堂，要清楚：

1. 物件導向的三大核心概念：封裝 / 繼承 / 多型。  
2. `@property`、`@classmethod`、`@staticmethod` 的實際用途。  
3. 「繼承」與「組合」的差異與常見誤用。  
4. 能設計簡單的 class hierarchy（小型物件模型）。  
5. 能用 OOP 做簡單的 polymorphism（行為一致介面）。  

---

# 🧩 課程大綱（講解 30 分鐘）

## 1. 封裝（Encapsulation）

封裝強調兩件事：

1. **資料包在物件裡，不隨便暴露或被外部隨便改。**  
2. **行為應與資料綁定。**

### 壞例子（沒有封裝）

```python
# 壞例子：所有邏輯都在外部控制
car_speed = 0

def accelerate():
    global car_speed
    car_speed += 10

def brake():
    global car_speed
    car_speed = max(car_speed - 10, 0)
```

問題：

- 全域變數到處被改

- accelerate/brake 對 car_speed 的依賴非常鬆散

- 要支援 2 台車？整個程式爆炸

### 正確封裝（用 class）
```python
class Car:
    def __init__(self):
        self._speed = 0

    @property
    def speed(self):
        return self._speed

    def accelerate(self):
        self._speed += 10

    def brake(self):
        self._speed = max(self._speed - 10, 0)
```

好處：

- 每台車有自己的速度

- 行為（accelerate / brake）不會錯設別台的狀態

- 外部不能亂改 _speed（封裝性）

## 2. 繼承（Inheritance）

「B 是 A 的一種」時，才使用繼承。

### 基本例子

```python
class Animal:
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"
```

使用：
```python
animals = [Dog(), Cat(), Dog()]
for a in animals:
    print(a.speak())
```

重點：

- Dog 繼承 Animal 的所有屬性與方法。

- 子類別可以覆寫（override）父類別的方法。

## 3. 多型（Polymorphism）：行為一致介面

多型 = 不同類別但有同樣的方法接口 → 可互換。

例子（延續上面）：

```python
def make_animal_speak(animal: Animal):
    print(animal.speak())
```

你可以傳：

- Dog()

- Cat()

- Pig()

都可以，只要它們有 .speak()。

## 4. 組合（Composition） vs 繼承（Inheritance）

非常重要的一堂課重點：實務上組合比繼承更常用！

類似狀態下，絕不要亂繼承

壞例子（錯誤繼承）：

```python
class Engine:
    def start(self): pass

class Car(Engine):  # ← 這很明顯是錯的
    pass
```
邏輯上：車有引擎，但車不是引擎。

**正確用組合**
```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return self.engine.start()
```

設計原則：

- 當 A「有」B → 用組合（has-a）

- 當 A「是」B → 用繼承（is-a）

## 5. @property、@classmethod、@staticmethod
### 5.1 @property：把方法包裝成欄位

好用情境：

- 讓外部像讀屬性一樣讀資料，但不能直接改動。
- 可以參考一下這一篇文章寫的內容，寫的很棒[@property是什麼](https://www.maxlist.xyz/2019/12/25/python-property/)
```python
class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price
```

### 5.2 @classmethod：用 class 本身當第一參數

典型用途：

- 建立 alternate constructor（不同的初始化方式）
```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["price"])
```

### 5.3 @staticmethod：與 class 無關，但放 class 裡整理語意

適合放工具函式：
```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
```


## 6. 實作：設計簡單 Payment 系統（30 分）
題目說明

請設計一組 class 模型，用來描述支付行為。

規格：

(1) 基本類別 PaymentMethod（抽象介面）

- method：pay(amount)

- 不需實作，子類別必須 override。

(2) 子類別：CreditCardPayment

- 欄位：card_number

- pay 行為：回傳字串 "Pay {amount} using credit card {card_number}"

(3) 子類別：LinePayPayment

- 欄位：user_id

- pay 行為：回傳 "Pay {amount} using LinePay user {user_id}"

(4) PaymentProcessor（使用 Composition）

- 欄位：payment_method（任何 PaymentMethod）

- method：process(amount) → 呼叫 payment_method.pay(amount)

(5) 驗收測試：

```python
p1 = PaymentProcessor(CreditCardPayment("1234-5678"))
p2 = PaymentProcessor(LinePayPayment("U001"))

print(p1.process(100))
print(p2.process(200))
```

## 參考答案（含講解）

```python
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
```

講解：

- 抽象基底類別（ABC）：
PaymentMethod 提供統一介面 .pay()，但不實作。
→ 這是多型的基礎：不同付款方式行為不同，但介面一致。

- 繼承：
CreditCardPayment, LinePayPayment 都繼承 PaymentMethod。

- override：
子類別各自實作自己的 pay()。

- 組合（Composition）：
PaymentProcessor "擁有" 一個 PaymentMethod。
可自由替換，不用改 PaymentProcessor 的程式碼。



## 延伸練習（含解說）
延伸 1：加入第三種付款方式（例如：ATM）

練習內容：

- 建立新的 class ATMPayment。

- 需繼承 PaymentMethod。

- .pay(amount) 回傳 "Pay {amount} via ATM account {account}"。

這練習主要是讓你熟悉：
→ 新增一個功能不該影響原本架構（開放封閉原則）。

## 延伸 2：把 PaymentProcessor 做成「策略模式」（Strategy Pattern）

你可以讓 PaymentProcessor 支援：

- .set_method() → 動態換付款方式

- .process() → 永遠呼叫當前 method

修改版：

```python
class PaymentProcessor:
    def __init__(self, method: PaymentMethod = None):
        self.method = method

    def set_method(self, method: PaymentMethod):
        self.method = method

    def process(self, amount: int):
        if not self.method:
            raise ValueError("尚未設定付款方式")
        return self.method.pay(amount)
```

策略模式的精神：

- PaymentProcessor 不需要知道每個付款方式是怎麼做的

- 任何付款方法符合 pay() 介面即可

這是在 LLM gateway、ML model router、中台 API 中大量使用的模式。

## 延伸 3：使用 @classmethod 做 alternate constructor

```python
class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self.card_number = card_number

    @classmethod
    def from_last4(cls, last4: str):
        return cls(f"****-****-****-{last4}")

    def pay(self, amount: int) -> str:
        return f"Pay {amount} using credit card {self.card_number}"
```

使用：

```python
p = CreditCardPayment.from_last4("1888")
processor = PaymentProcessor(p)
print(processor.process(500))
```

好處：

- 建構子邏輯集中在 class 裡（不用到處寫規則）

- API 更乾淨

## 本堂小結

### 現在應該理解：

1. 封裝：資料 + 行為綁在一起、避免亂改資料。

2. 繼承：用於「is-a」關係，建立一致介面。

3. 多型：介面一致、實作可變 → 提高可擴充性。

4. 組合 > 繼承：真實專案更常用組合。

5. property / classmethod / staticmethod：Python 寫 OOP 常用技巧。



## 補充教學：@property、@classmethod、@staticmethod、ABC / abstractmethod、策略模式、alternate constructor


---

# 1. `@property`、`@classmethod`、`@staticmethod` 詳細介紹

我們先釐清一個概念：**在 class 裡的函式，本質上就是「各種不同型態的方法（method）」**。  
在 Python 裡，最常用的三種就是：

- instance method（預設，第一個參數是 `self`）
- class method（第一個參數是 `cls`）
- static method（沒有 `self` / `cls`）

### 1.1 `@property`：把「方法」偽裝成「屬性」

你可以先把 `@property` 想成：

> 有些東西「看起來像欄位」，但是實際上背後需要計算或驗證 → 用 `@property`。

基本寫法：

```python
class Product:
    def __init__(self, price: float, tax_rate: float):
        self._price = price         # 真正儲存資料的欄位（多半用底線）
        self._tax_rate = tax_rate   # 內部使用

    @property
    def price(self) -> float:
        """對外暴露的屬性：外部用 product.price 讀取"""
        return self._price
```

用法:

```python
p = Product(100, 0.05)
print(p.price)   # 注意：這裡是「沒有括號」的，像在讀欄位
```
但實際上，price 底下是個 method，這是 @property 在做的事。

### 1.1.1 加上 setter（允許修改）

有時候你會希望：

- 外部可以改 price，但你要檢查價格不能是負的。
那就加上 setter：

```python
class Product:
    def __init__(self, price: float, tax_rate: float):
        self._price = price
        self._tax_rate = tax_rate

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if value < 0:
            raise ValueError("price 不能是負的")
        self._price = value
```

用法：

```python
p = Product(100, 0.05)
p.price = 120      # 實際上會走到 price.setter 的 function
print(p.price)
```

### 1.1.2 為什麼不用普通 method？

你可以想像一個 API 一開始長這樣：

```python
product.get_price()
product.set_price(100)
```

後來你覺得直接 product.price 比較好看、比較符合 Python 風格，就想改成 product.price。
如果你用 @property，就可以：

- 對「外部呼叫者」來說，從 .get_price() 轉到 .price 時，可以保留舊 API ／或漸進式轉換。

- 把「讀取 / 設定」邏輯集中管理（驗證、計算、轉型等）。

重點：@property 是語法糖，讓你用「屬性語法」包裝背後的 method。

### 1.2 @classmethod：第一個參數是 cls，操作「類別本身」

定義：

    class method 的第一個參數不是 self，而是 cls（class 本身）。
    它主要用在「以 class 為單位」做一些事情，最常見用法是 alternate     constructor（替代建構子）。

基本範例：

```python
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @classmethod
    def from_dict(cls, data: dict):
        """alternate constructor：從 dict 建立物件"""
        return cls(name=data["name"], price=data["price"])
```

用法：

```python
data = {"name": "Book", "price": 300}
p = Product.from_dict(data)  # 呼叫的是 class method，不是 instance method
```

這裡的 **cls** 就是 **Product** 這個類別本身，所以 **cls(...)** 等於 **Product(...)**。
如果未來你有子類別繼承 Product，cls 會自動指到子類別，這就是 classmethod 比 staticmethod 更適合拿來做 constructor 的原因。



### 1.3 @staticmethod：放在 class 底下的純函式

定義：

    static method 沒有 self、也沒有 cls，就只是一個「放在 class namespace 裡的普通函式」。

用途：

    把邏輯上屬於這個 class 的工具函式集中在 class 裡，而不是散在 module 頂端。

不需要存取 instance 屬性（self）或 class 屬性（cls）。

範例：

```python
class MathUtils:
    @staticmethod
    def add(a: int, b: int) -> int:
        return a + b
```

用法：
```python
result = MathUtils.add(3, 5)
```

跟 module 級別的 def add(a, b): ... 本質上差不多，差別在於「語意」：
你看到 MathUtils.add() 就知道這是「跟 MathUtils 類別相關的工具」。

### 1.4 三種method比較：

| 類型              | 第一個參數  | 能不能存取 instance 狀態 | 能不能存取 class 狀態   | 常見用途                                 |
| --------------- | ------ | ----------------- | ---------------- | ------------------------------------ |
| instance method | `self` | ✅                 | ✅（透過 type(self)） | 一般的物件行為                              |
| class method    | `cls`  | ❌（沒有 self）        | ✅                | alternate constructor、class-level 操作 |
| static method   | 無      | ❌                 | ❌                | 工具函式，僅是放在 class 底下做分類                |


## 2. from abc import ABC, abstractmethod 與 ABC 是什麼？

這一段是在解釋這句：

```python
from abc import ABC, abstractmethod
```

2.1 抽象基底類別（Abstract Base Class）

定義（口語版）：

    抽象基底類別 = 只定義「介面長怎樣」，不負責具體實作的類別。
    它通常只告訴你：子類別至少要實作哪些方法。

在 Python 裡，我們這樣寫：
```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int) -> str:
        pass
```

說明：

- class PaymentMethod(ABC)：
表示 PaymentMethod 是「抽象類別」而不是一般具體類別。

- @abstractmethod：
在 PaymentMethod 裡標記 pay 為「抽象方法」，代表：

- 這個方法在基底類別裡沒有實作

- 所有子類別都必須實作它

直接這樣寫會怎樣？

```python
m = PaymentMethod()
```

會錯：因為抽象類別不能直接被實例化（instantiate）。
你必須寫一個子類別實作 pay() 才可以：

```python
class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def pay(self, amount: int) -> str:
        return f"Pay {amount} using credit card {self.card_number}"

m = CreditCardPayment("1234-5678")  # OK
```


重點：

ABC 幫你在「語意 & 執行階段」都確保：

- 抽象類別不可直接用。

- 子類別沒實作抽象方法會報錯。

用在團隊開發時，可以明確約束 interface，避免有人忘了實作需要的方法。

## 3. 策略模式（Strategy Pattern）詳細解說

先用白話定義：

    策略模式：
    把「可替換的行為」抽象成同一個介面，實際邏輯放在各種「策略類別」裡，
    呼叫方只要持有這個介面，就可以在不改程式碼的情況下，動態切換行為。

### 3.1 沒用策略模式的情況：if-else 地獄

例如你做一個支付處理：

```python
def process_payment(method: str, amount: int):
    if method == "credit_card":
        # 信用卡付款邏輯
        ...
    elif method == "linepay":
        # LinePay 付款邏輯
        ...
    elif method == "atm":
        # ATM 付款邏輯
        ...
    else:
        raise ValueError("不支援的支付方式")
```

問題：

- 每新增一種支付方式，就要改這個 function。

- 這個 function 會越長越肥。

- 對測試也很痛苦。

### 3.2 用策略模式重構

先定義抽象介面（基底類別）：

```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int) -> str:
        pass
```

再定義各種策略（具體實作）：

```python
class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def pay(self, amount: int) -> str:
        return f"Pay {amount} using credit card {self.card_number}"


class LinePayPayment(PaymentMethod):
    def __init__(self, user_id: str):
        self.user_id = user_id

    def pay(self, amount: int) -> str:
        return f"Pay {amount} using LinePay user {self.user_id}"
```

PaymentProcessor 使用「策略」，而不是關心方法細節：


```python
class PaymentProcessor:
    def __init__(self, method: PaymentMethod):
        self.method = method

    def set_method(self, method: PaymentMethod):
        """允許在 runtime 切換策略"""
        self.method = method

    def process(self, amount: int) -> str:
        if not self.method:
            raise ValueError("尚未設定付款方式")
        return self.method.pay(amount)
```

使用方式：
```python
processor = PaymentProcessor(CreditCardPayment("1234-5678"))
print(processor.process(100))

# 動態切換策略
processor.set_method(LinePayPayment("U001"))
print(processor.process(200))
```

優點：

1. 新增支付方式時，只要新增一個 class，完全不用動 PaymentProcessor。

2. PaymentProcessor 測試時，可以很容易塞進一個 fake/mock 的 PaymentMethod。

3. 邏輯拆散成多個小 class，維護與擴充都容易。

在 LLM / ML 系統裡會常用這個 pattern，例如：

- ModelSelectionStrategy：依照 request 條件決定要 call 哪個模型。

- RetryStrategy：不同服務有不同 retry/backoff 策略。

- RoutingStrategy：依據租戶 / feature flag / A/B test 決定走哪條路。

## 4. 使用 @classmethod 做 Alternate Constructor（詳細）

這邊再用一個完整案例把概念講清楚。

### 4.1 問題場景

你有一個 class：

```python
class DBClient:
    def __init__(self, host: str, port: int, user: str, password: str, db: str):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.db = db
```

一般建立方式：

```python
client = DBClient("localhost", 5432, "user", "pass", "mydb")
```

但是實務上你常常會遇到不同來源的設定：

- .env / 環境變數

- config 檔（YAML / JSON）

- 一個 connection string "postgres://user:pass@host:5432/db"

如果每種建立方式都讓呼叫者自己 parse，那你的系統會到處出現重複的 parsing code。

### 4.2 用 @classmethod 把「建立規則」收進 class 裡

```python
import os
from urllib.parse import urlparse

class DBClient:
    def __init__(self, host: str, port: int, user: str, password: str, db: str):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.db = db

    @classmethod
    def from_env(cls):
        """從環境變數建立 DBClient"""
        host = os.environ["DB_HOST"]
        port = int(os.environ["DB_PORT"])
        user = os.environ["DB_USER"]
        password = os.environ["DB_PASSWORD"]
        db = os.environ["DB_NAME"]
        return cls(host, port, user, password, db)

    @classmethod
    def from_dsn(cls, dsn: str):
        """從 DSN string 建立 DBClient，例如 postgres://user:pass@host:5432/db"""
        parsed = urlparse(dsn)
        host = parsed.hostname
        port = parsed.port
        user = parsed.username
        password = parsed.password
        db = parsed.path.lstrip("/")
        return cls(host, port, user, password, db)
```

使用方式：

```python
client1 = DBClient.from_env()
client2 = DBClient.from_dsn("postgres://user:pass@localhost:5432/mydb")
```

### 4.3 這樣做的好處

1. 建立流程集中管理

- 所有「怎麼建立 DBClient」的邏輯都寫在 class 內。

- 外部只要呼叫 from_env() / from_dsn()，不用在每個檔案自己 parse。

2. 避免重複程式碼（DRY）

- 你不會在 10 個地方複製貼上同樣的 os.environ[...] / urlparse。

3. 更好測試

- 可以直接對 DBClient.from_env() 寫測試，mock env。

- 不會散落在別的 module 裡。

4. 跟繼承搭配（class-aware）

- 如果有子類別繼承 DBClient，呼叫 SubDBClient.from_env()，cls 就會是 SubDBClient，
- 也就是說 alternate constructor 對子類別也能用。

- 這是 @staticmethod 辦不到的。