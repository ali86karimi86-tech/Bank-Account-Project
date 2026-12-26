
import arabic_reshaper
from bidi.algorithm import get_display


# تابع نمایش صحیح متن فارسی
def fa(text):
    reshaped_text = arabic_reshaper.reshape(str(text))
    return get_display(reshaped_text)


class BankAccount:

    # سازنده کلاس
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self.balance = balance
        self._history = []

    # دریافت موجودی
    @property
    def balance(self):
        return self._balance

    # تغییر موجودی با اعتبارسنجی
    @balance.setter
    def balance(self, value):

        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # واریز وجه
    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount

        self._history.append(f"Deposit: {amount}")

    # برداشت وجه
    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if self.balance < amount:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount

        self._history.append(f"Withdraw: {amount}")

    # نمایش تاریخچه تراکنش‌ها
    @property
    def history(self):
        return self._history.copy()

    # تعداد تراکنش‌ها
    def __len__(self):
        return len(self._history)

    # دسترسی به تراکنش با ایندکس
    def __getitem__(self, index):
        return self._history[index]

    # نمایش اطلاعات حساب
    def __str__(self):
        return fa(f"حساب {self.owner} | موجودی: {self.balance} تومان")

    # نمایش فنی شیء
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    # مقایسه برابری دو حساب
    def __eq__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    # مقایسه کوچک‌تر بودن دو حساب
    def __lt__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    # جمع دو حساب
    def __add__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # افزایش موجودی با عملگر +=
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # غیرفعال کردن حساب
    def close_account(self):
        self.is_active = False

    # تبدیل موجودی به float
    def __float__(self):
        return float(self.balance)

    # بررسی وضعیت منطقی حساب
    def __bool__(self):

        if self.is_active and self.balance > 0:
            return True
        else:
            return False


# تابع اصلی برای تست پروژه
def main():

    print(fa("سیستم مدیریت حساب بانکی"))

    # ساخت حساب
    account = BankAccount("Ali", 5000)

    print(account)

    # واریز و برداشت
    account.deposit(2000)
    account.withdraw(1000)

    print(fa(f"تاریخچه: {account.history}"))
    print(fa(f"تعداد تراکنش‌ها: {len(account)}"))
    print(fa(f"اولین تراکنش: {account[0]}"))

    # بررسی موجودی منفی
    try:
        account.balance = -500

    except ValueError as error:
        print(fa(f"خطا: {error}"))

    # ساخت حساب دوم
    acc2 = BankAccount("Reza", 3000)

    # مقایسه حساب‌ها
    print(fa(f"برابری: {account == acc2}"))
    print(fa(f"بزرگ‌تر بودن حساب اول: {account > acc2}"))

    # جمع دو حساب
    acc3 = account + acc2
    print(fa(f"حساب جدید: {acc3}"))

    # استفاده از عملگر +=
    account += 1000

    print(fa(f"موجودی بعد از افزایش: {account.balance}"))

    # غیرفعال کردن حساب
    account.close_account()

    try:
        account.deposit(500)

    except ValueError as error:
        print(fa(f"خطا: {error}"))

    # تبدیل موجودی به float
    print(fa(f"موجودی به صورت float: {float(account)}"))

    # بررسی وضعیت حساب
    if account:
        print(fa("حساب فعال و دارای موجودی است."))

    else:
        print(fa("حساب غیرفعال است یا موجودی ندارد."))


# اجرای برنامه
if __name__ == "__main__":
    main()
