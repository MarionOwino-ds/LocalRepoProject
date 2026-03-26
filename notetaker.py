import json
from datetime import datetime

DATA_FILE = "notes.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"tasks": [], "money": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_task():
    task = input("Enter task description: ")
    data = load_data()
    data["tasks"].append({
        "task": task,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    save_data(data)
    print("Task added!")

def view_tasks():
    data = load_data()
    if not data["tasks"]:
        print("No tasks yet.")
        return
    print("\nYour Tasks:")
    for i, t in enumerate(data["tasks"], 1):
        print(f"{i}. {t['task']}  [{t['date']}]")

def add_money():
    try:
        amount = float(input("Enter amount (positive = income, negative = expense): "))
        desc = input("Enter description: ")
        data = load_data()
        data["money"].append({
            "amount": amount,
            "description": desc,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        save_data(data)
        print("Money entry added!")
    except:
        print("Please enter a valid number for amount.")

def view_money():
    data = load_data()
    if not data["money"]:
        print("No money entries yet.")
        return
    print("\nMoney Tracker:")
    total = 0
    for m in data["money"]:
        total += m["amount"]
        sign = "🟢" if m["amount"] > 0 else "🔴"
        print(f"{sign} {m['date']} | {m['description']}: KES {m['amount']:,.2f}")
    print(f"\nCurrent Balance: KES {total:,.2f}")

def main():
    while True:
        print("\n" + "="*40)
        print("   Simple Notetaker & Money Tracker")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Add Money (Income/Expense)")
        print("4. View Money Tracker")
        print("5. Exit")
        
        choice = input("\nChoose an option (1-5): ")
        
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            add_money()
        elif choice == "4":
            view_money()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()