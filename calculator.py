"""
シンプルな計算機プログラム
（履歴表示機能付き）
"""

# グローバル変数：計算履歴を保存
history = []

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

def add_to_history(operation, num1, num2, result):
    """計算結果を履歴に追加"""
    history.append(f"{operation}: {num1} と {num2} = {result}")

def show_history():
    """計算履歴を表示"""
    if not history:
        print("履歴はまだありません")
        return
    
    print("\n=== 計算履歴 ===")
    for i, record in enumerate(history, 1):
        print(f"{i}. {record}")
    print()

def calculator():
    """メインの計算機関数"""
    print("=== シンプル計算機 ===")
    print("操作を選択してください:")
    print("1. 足し算")
    print("2. 引き算")
    print("3. 掛け算")
    print("4. 割り算")
    print("5. 計算履歴表示")
    print("6. 終了")
    
    while True:
        choice = input("\n選択 (1/2/3/4/5/6): ")
        
        if choice == "6":
            print("終了します。")
            break
        
        elif choice == "5":
            show_history()
        
        elif choice in ("1", "2", "3", "4"):
            try:
                num1 = float(input("最初の数を入力: "))
                num2 = float(input("次の数を入力: "))
                
                if choice == "1":
                    result = add(num1, num2)
                    print(f"{num1} + {num2} = {result}")
                    add_to_history("足し算", num1, num2, result)
                elif choice == "2":
                    result = subtract(num1, num2)
                    print(f"{num1} - {num2} = {result}")
                    add_to_history("引き算", num1, num2, result)
                elif choice == "3":
                    result = multiply(num1, num2)
                    print(f"{num1} × {num2} = {result}")
                    add_to_history("掛け算", num1, num2, result)
                elif choice == "4":
                    result = divide(num1, num2)
                    print(f"{num1} ÷ {num2} = {result}")
                    add_to_history("割り算", num1, num2, result)
            except ValueError:
                print("エラー: 正しい数を入力してください")
        else:
            print("無効な選択です。もう一度試してください。")

if __name__ == "__main__":
    calculator()
