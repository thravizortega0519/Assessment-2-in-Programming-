import time
import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()


print("\nMabuhay! Welcome to Zivarht's Vending Machine!")
speak("Mabuhay! Welcome to Zivarht's vending machine")
time.sleep(2)


items = {
    "A1": {"name": "Water", "price": 1.00, "stock": 10},
    "A2": {"name": "Mountain Dew", "price": 3.50, "stock": 12},
    "A3": {"name": "Pringles", "price": 5.25, "stock": 0},
    "B1": {"name": "Hershey's", "price": 7.95, "stock": 6},
    "B2": {"name": "Nova Chips", "price": 7.49, "stock": 4},
    "B3": {"name": "Gatorade", "price": 8.50, "stock": 7}
}


def show_items():
    print("\n------ MENU ------")
    for code, item in items.items():
        print(f"{code}: {item['name']} - AED {item['price']} (Stock: {item['stock']})")
    print("------------------")


def pay(total):
    speak(f"Your total is {total} dirhams")
    while True:
        method = input("Card or Cash? ").lower()
        if method == "card":
            speak("Processing card payment")
            print("Processing card payment...")
            time.sleep(1)
            speak("Payment successful")
            return True

        elif method == "cash":
            try:
                cash = float(input(f"Insert cash (AED {total}): "))
                if cash < total:
                    speak("Not enough cash")
                    print("Not enough money.")
                else:
                    change = cash - total
                    speak("Payment successful")
                    if change > 0:
                        print(f"Change: AED {change:.2f}")
                    return True
            except ValueError:
                print("Enter a valid amount.")
        else:
            print("Invalid payment method.")


def order():
    cart = []
    total = 0

    show_items()

    while True:
        code = input("Enter item code (or Done): ").capitalize()
        if code == "Done":
            break

        if code not in items or items[code]["stock"] <= 0:
            speak("Item not available")
            print("Item not available.")
            continue

        qty = int(input("Quantity: "))
        if qty > items[code]["stock"]:
            qty = items[code]["stock"]

        cart.append((code, qty))
        total += items[code]["price"] * qty
        print(f"Added {qty} {items[code]['name']}")

        more = input("Add more? (yes/no): ").lower()
        if more != "yes":
            break

    if not cart:
        speak("No items selected")
        print("No items selected.")
        return

    print(f"\nTotal: AED {total:.2f}")
    if pay(total):
        speak("Thank you for your purchase")
        print("\n--- RECEIPT ---")
        for code, qty in cart:
            items[code]["stock"] -= qty
            print(f"{qty} x {items[code]['name']}")
        print("Thank you! Have a nice day!")

order()
