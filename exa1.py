# exa1.py

# 取得使用者輸入的兩個數字
a = float(input("請輸入第一個數字："))
b = float(input("請輸入第二個數字："))

# 計算並輸出加法
print(f"{a} + {b} = {a + b}")

# 計算並輸出減法
print(f"{a} - {b} = {a - b}")

# 計算並輸出乘法
print(f"{a} * {b} = {a * b}")

# 計算並輸出除法，避免除以零
if b != 0:
    print(f"{a} / {b} = {a / b}")
else:
    print("除法無法計算：除數不能為 0")
