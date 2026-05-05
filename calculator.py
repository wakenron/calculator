"""
シンプルな計算機プログラム
"""

def add(x, y):
    """足し算"""
    return x + y

def subtract(x, y):
    """引き算"""
    return x - y

def multiply(x, y):
    """掛け算"""
    return x * y

def divide(x, y):
    """割り算"""
    if y == 0:
        return "エラー: 0で割ることはできません"
    return x / y

def calculator():
    """メインの計算機関数"""
    print("=== シンプル計算機 ===")
    print("操作を選択してください:")
    print("1. 足し算")
    print("2. 引き算")
    print("3. 掛け算")
    print("4. 割り算")
    print("5. 終了")
    
    while True:
        choice = input("\n選択 (1/2/3/4/5): ")
        
        if choice == "5":
            print("終了します。")
            break
        
        if choice in ("1", "2", "3", "4"):
            try:
                num1 = float(input("最初の数を入力: "))
                num2 = float(input("次の数を入力: "))
                
                if choice == "1":
                    print(f"{num1} + {num2} = {add(num1, num2)}")
                elif choice == "2":
                    print(f"{num1} - {num2} = {subtract(num1, num2)}")
                elif choice == "3":
                    print(f"{num1} × {num2} = {multiply(num1, num2)}")
                elif choice == "4":
                    result = divide(num1, num2)
                    print(f"{num1} ÷ {num2} = {result}")
            except ValueError:
                print("エラー: 正しい数を入力してください")
        else:
            print("無効な選択です。もう一度試してください。")

if __name__ == "__main__":
    calculator()
