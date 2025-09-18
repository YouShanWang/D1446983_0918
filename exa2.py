# exa2.py

# 取得使用者輸入的三個數字
a = float(input("請輸入第一個數字："))
b = float(input("請輸入第二個數字："))
c = float(input("請輸入第三個數字："))

# 計算平均值
average = (a + b + c) / 3

# 輸出平均值，保留兩位小數
print(f"{a}, {b}, {c} 的平均值是 {average:.2f}")
