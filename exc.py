# exc.py
# 整合度量衡轉換程式
# 功能：
# 1. 可選擇三種轉換類型：長度、溫度、重量
# 2. 使用者輸入一個數值，程式會計算兩個單位互轉的結果

# -------------------------------
# 長度轉換函式
# -------------------------------
def length_conversion(value):
    km = float(value)              # 將輸入視為公里
    miles = km * 0.621371          # 公里 → 英里
    print(f"{km} 公里 = {miles:.4f} 英里")
    
    miles_input = float(value)     # 同一數值視為英里
    km_converted = miles_input / 0.621371
    print(f"{miles_input} 英里 = {km_converted:.4f} 公里")

# -------------------------------
# 溫度轉換函式
# -------------------------------
def temperature_conversion(value):
    c = float(value)               # 將輸入視為攝氏
    f = c * 9/5 + 32               # 攝氏 → 華氏
    print(f"{c} °C = {f:.2f} °F")
    
    f_input = float(value)         # 同一數值視為華氏
    c_converted = (f_input - 32) * 5/9
    print(f"{f_input} °F = {c_converted:.2f} °C")

# -------------------------------
# 重量轉換函式
# -------------------------------
def weight_conversion(value):
    kg = float(value)              # 將輸入視為公斤
    lb = kg * 2.20462              # 公斤 → 磅
    print(f"{kg} 公斤 = {lb:.2f} 磅")
    
    lb_input = float(value)        # 同一數值視為磅
    kg_converted = lb_input / 2.20462
    print(f"{lb_input} 磅 = {kg_converted:.2f} 公斤")

# -------------------------------
# 主程式
# -------------------------------
print("整合度量衡轉換程式")
print("請選擇轉換類型：")
print("1: 長度 (公里 ↔ 英里)")
print("2: 溫度 (攝氏 ↔ 華氏)")
print("3: 重量 (公斤 ↔ 磅)")

option = input("請輸入選項 (1/2/3)：")
value = input("請輸入數值：")  # 單一數值輸入

if option == "1":
    length_conversion(value)
elif option == "2":
    temperature_conversion(value)
elif option == "3":
    weight_conversion(value)
else:
    print("選項錯誤！請輸入 1、2 或 3。")
