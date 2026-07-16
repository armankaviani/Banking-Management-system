import tkinter as tk
from tkinter import messagebox

# -------------------------
# کلاس والد: اطلاعات پایه شخص
# -------------------------
class Person:
    def __init__(self, name, national_id):
        self.name = name
        self.national_id = national_id

# -------------------------
# کلاس فرزند: مشتری
# -------------------------
class Customer(Person):
    def __init__(self, name, national_id):
        super().__init__(name, national_id)
        self.accounts = []
        self.transactions = 0

    def add_account(self, account):
        self.accounts.append(account)

# -------------------------
# کلاس نوه: مشتری بانکی با وضعیت تراکنش
# -------------------------
class BankCustomer(Customer):
    def __init__(self, name, national_id, account_number):
        super().__init__(name, national_id)
        self.add_account(Account(account_number))

    @property
    def status(self):
        return "کاربر متعهد" if self.transactions > 3 else "کاربر جدید"


# -------------------------
# کلاس حساب
# -------------------------
class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True


# -------------------------
# کلاس بانک
# -------------------------
class Bank:
    def __init__(self):
        self.customers = []

    # اضافه کردن مشتری
    def add_customer(self, name, nid, acc_number):
        new_c = BankCustomer(name, nid, acc_number)
        self.customers.append(new_c)
        return new_c

    def find_customer_by_nid(self, nid):
        for c in self.customers:
            if c.national_id == nid:
                return c
        return None

    def find_customer_by_account(self, acc_number):
        for c in self.customers:
            for a in c.accounts:
                if a.account_number == acc_number:
                    return c, a
        return None, None


# -------------------------
# شروع GUI
# -------------------------
bank = Bank()
root = tk.Tk()
root.title("Bank System - Tkinter")
root.geometry("500x600")

# -------------------------
# توابع عملیاتی دکمه‌ها
# -------------------------
def add_customer_gui():
    name = entry_name.get()
    nid = entry_nid.get()
    acc_number = entry_acc.get()
    if not (name and nid and acc_number):
        messagebox.showerror("Error", "تمام فیلدها را پر کنید.")
        return
    bank.add_customer(name, nid, acc_number)
    messagebox.showinfo("Done", "مشتری و حساب اولیه اضافه شد.")
    entry_name.delete(0, tk.END)
    entry_nid.delete(0, tk.END)
    entry_acc.delete(0, tk.END)


def deposit_gui():
    acc_number = entry_trans_acc.get()
    try:
        amount = int(entry_amount.get())
    except:
        messagebox.showerror("Error", "مبلغ باید عدد باشد.")
        return
    customer, acc = bank.find_customer_by_account(acc_number)
    if not customer:
        messagebox.showerror("Error", "حساب پیدا نشد.")
        return
    acc.deposit(amount)
    customer.transactions += 1
    messagebox.showinfo("Done", f"واریز انجام شد. وضعیت مشتری: {customer.status}")


def withdraw_gui():
    acc_number = entry_trans_acc.get()
    try:
        amount = int(entry_amount.get())
    except:
        messagebox.showerror("Error", "مبلغ باید عدد باشد.")
        return
    customer, acc = bank.find_customer_by_account(acc_number)
    if not customer:
        messagebox.showerror("Error", "حساب پیدا نشد.")
        return
    if acc.withdraw(amount):
        customer.transactions += 1
        messagebox.showinfo("Done", f"برداشت انجام شد. وضعیت مشتری: {customer.status}")
    else:
        messagebox.showerror("Error", "موجودی کافی نیست.")


def show_customers():
    text_output.delete("1.0", tk.END)
    for c in bank.customers:
        text_output.insert(tk.END, f"{c.name} - {c.national_id} - وضعیت: {c.status}\n")
        for a in c.accounts:
            text_output.insert(tk.END, f"   حساب: {a.account_number} | موجودی: {a.balance}\n")
        text_output.insert(tk.END, "---------------------------------\n")


def search_customer():
    nid = entry_search_nid.get()
    customer = bank.find_customer_by_nid(nid)
    if not customer:
        messagebox.showerror("Error", "مشتری پیدا نشد.")
        return
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, f"{customer.name} - {customer.national_id} - وضعیت: {customer.status}\n")
    for a in customer.accounts:
        text_output.insert(tk.END, f"   حساب: {a.account_number} | موجودی: {a.balance}\n")


# -------------------------
# ساخت رابط گرافیکی دکمه‌ها
# -------------------------
tk.Label(root, text="Bank Management System", font=("Arial", 16)).pack(pady=3)

# ---------- فرم مشتری ----------
tk.Label(root, text="افزودن مشتری و حساب اولیه", font=("Arial", 12, "bold")).pack(pady=3)
frame_customer = tk.Frame(root)
frame_customer.pack(pady=2)

tk.Label(frame_customer, text="نام:").grid(row=0, column=0, sticky="w", padx=5, pady=1)
entry_name = tk.Entry(frame_customer)
entry_name.grid(row=0, column=1, pady=1)

tk.Label(frame_customer, text="کدملی:").grid(row=1, column=0, sticky="w", padx=5, pady=1)
entry_nid = tk.Entry(frame_customer)
entry_nid.grid(row=1, column=1, pady=1)

tk.Label(frame_customer, text="شماره حساب:").grid(row=2, column=0, sticky="w", padx=5, pady=1)
entry_acc = tk.Entry(frame_customer)
entry_acc.grid(row=2, column=1, pady=1)

tk.Button(frame_customer, text="افزودن مشتری و حساب اولیه", command=add_customer_gui).grid(row=3, column=0, columnspan=2, pady=2)

# ---------- فرم تراکنش ----------
tk.Label(root, text="تراکنش", font=("Arial", 12, "bold")).pack(pady=3)
frame_trans = tk.Frame(root)
frame_trans.pack(pady=2)

tk.Label(frame_trans, text="شماره حساب:").grid(row=0, column=0, sticky="w", padx=5, pady=1)
entry_trans_acc = tk.Entry(frame_trans)
entry_trans_acc.grid(row=0, column=1, pady=1)

tk.Label(frame_trans, text="مبلغ:").grid(row=1, column=0, sticky="w", padx=5, pady=1)
entry_amount = tk.Entry(frame_trans)
entry_amount.grid(row=1, column=1, pady=1)

tk.Button(frame_trans, text="واریز", command=deposit_gui).grid(row=2, column=0, pady=2)
tk.Button(frame_trans, text="برداشت", command=withdraw_gui).grid(row=2, column=1, pady=2)

# ---------- جستجوی مشتری ----------
tk.Label(root, text="جستجوی مشتری با کد ملی", font=("Arial", 12, "bold")).pack(pady=3)
frame_search = tk.Frame(root)
frame_search.pack(pady=2)

tk.Label(frame_search, text="کد ملی:").grid(row=0, column=0, sticky="w", padx=5, pady=1)
entry_search_nid = tk.Entry(frame_search)
entry_search_nid.grid(row=0, column=1, pady=1)
tk.Button(frame_search, text="جستجو", command=search_customer).grid(row=0, column=2, padx=5)

# ---------- نمایش مشتریان ----------
tk.Button(root, text="نمایش همه مشتریان", command=show_customers).pack(pady=2)
text_output = tk.Text(root, height=12)
text_output.pack(pady=2)

root.mainloop()
