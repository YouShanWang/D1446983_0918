# exb.py
# 度量衡轉換
# 功能：長度 / 溫度 / 重量的單位互轉
# 可以先選擇轉換類型，再選轉換方向，最後輸入數值

# -------------------------------
# 長度轉換函式
# -------------------------------
def length_conversion():
    print("\n長度轉換：公里 ↔ 英里")
    # 選擇轉換方向
    choice = input("選擇轉換方向 (1: 公里 → 英里, 2: 英里 → 公里)：")
    
    if choice == "1":
        # 公里 → 英里
        km = float(input("請輸入公里數："))  # 取得使用者輸入公里數
        miles = km * 0.621371                 # 公里轉英里公式
        print(f"{km} 公里 = {miles:.4f} 英里")  # 顯示結果，保留四位小數
    elif choice == "2":
        # 英里 → 公里
        miles = float(input("請輸入英里數："))
        km = miles / 0.621371                 # 英里轉公里公式
        print(f"{miles} 英里 = {km:.4f} 公里")
    else:
        print("選項錯誤！請輸入 1 或 2。")

# -------------------------------
# 溫度轉換函式
# -------------------------------
def temperature_conversion():
    print("\n溫度轉換：攝氏 ↔ 華氏")
    choice = input("選擇轉換方向 (1: 攝氏 → 華氏, 2: 華氏 → 攝氏)：")
    
    if choice == "1":
        # 攝氏 → 華氏
        c = float(input("請輸入攝氏溫度："))
        f = c * 9/5 + 32                      # 攝氏轉華氏公式
        print(f"{c} °C = {f:.2f} °F")          # 保留兩位小數
    elif choice == "2":
        # 華氏 → 攝氏
        f = float(input("請輸入華氏溫度："))
        c = (f - 32) * 5/9                    # 華氏轉攝氏公式
        print(f"{f} °F = {c:.2f} °C")
    else:
        print("選項錯誤！請輸入 1 或 2。")

# -------------------------------
# 重量轉換函式
# -------------------------------
def weight_conversion():
    print("\n重量轉換：公斤 ↔ 磅")
    choice = input("選擇轉換方向 (1: 公斤 → 磅, 2: 磅 → 公斤)：")
    
    if choice == "1":
        # 公斤 → 磅
        kg = float(input("請輸入公斤數："))
        lb = kg * 2.20462                      # 公斤轉磅公式
        print(f"{kg} 公斤 = {lb:.2f} 磅")
    elif choice == "2":
        # 磅 → 公斤
        lb = float(input("請輸入磅數："))
        kg = lb / 2.20462                      # 磅轉公斤公式
        print(f"{lb} 磅 = {kg:.2f} 公斤")
    else:
        print("選項錯誤！請輸入 1 或 2。")

# -------------------------------
# 主程式
# -------------------------------
print("度量衡轉換程式")
print("選擇要轉換的類型：")
print("1: 長度 (公里 ↔ 英里)")
print("2: 溫度 (攝氏 ↔ 華氏)")
print("3: 重量 (公斤 ↔ 磅)")

# 取得使用者選擇的轉換類型
option = input("請輸入選項 (1/2/3)：")

# 根據選項呼叫對應函式
if option == "1":
    length_conversion()
elif option == "2":
    temperature_conversion()
elif option == "3":
    weight_conversion()
else:
    print("選項錯誤！請輸入 1、2 或 3。")
