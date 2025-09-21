class ShoppingCart:
    def __init__(self):
        self.cart = {}
        self.items = {"apple": 1.50, "banana": 0.75, "milk": 2.99, "bread": 2.25}
        self.balance = 0.0
        
    def display_menu(self):
        print("\n1. Add item\n2. Remove item\n3. Update cart\n4. View cart\n5. Checkout\n6. Add balance\n7. Exit")
    
    def add_balance(self):
        try:
            amount = float(input("Add amount: ₱"))
            if amount > 0:
                self.balance += amount
                print(f"Balance: ₱{self.balance:.2f}")
        except ValueError:
            print("Invalid amount")
    
    def add_to_cart(self):
        print("Items:", ", ".join(self.items.keys()))
        item = input("Item to add: ").lower()
        if item in self.items:
            try:
                qty = int(input("Quantity: "))
                if qty > 0:
                    self.cart[item] = self.cart.get(item, 0) + qty
                    print(f"Added {qty} {item}")
            except ValueError:
                print("Invalid quantity")
        else:
            print("Item not available")
    
    def remove_from_cart(self):
        if not self.cart:
            print("Cart is empty")
            return
        
        item = input("Item to remove: ").lower()
        if item in self.cart:
            del self.cart[item]
            print(f"Removed {item}")
        else:
            print("Item not in cart")
    
    def update_cart(self):
        if not self.cart:
            print("Cart is empty")
            return
        
        item = input("Item to update: ").lower()
        if item in self.cart:
            try:
                new_qty = int(input("New quantity: "))
                if new_qty > 0:
                    self.cart[item] = new_qty
                    print(f"Updated {item}")
                else:
                    del self.cart[item]
            except ValueError:
                print("Invalid quantity")
        else:
            print("Item not in cart")
    
    def view_cart(self):
        if not self.cart:
            print("Cart is empty")
            return
        
        total = 0
        for item, qty in self.cart.items():
            price = self.items[item] * qty
            total += price
            print(f"{item}: {qty} x ₱{self.items[item]:.2f} = ₱{price:.2f}")
        print(f"Total: ₱{total:.2f}, Balance: ₱{self.balance:.2f}")
    
    def checkout(self):
        if not self.cart:
            print("Cart is empty")
            return
        
        total = sum(self.items[item] * qty for item, qty in self.cart.items())
        
        if total > self.balance:
            print("Insufficient balance")
            return
        
        self.balance -= total
        print(f"Purchase successful! Change: ₱{self.balance:.2f}")
        self.cart.clear()
        self.balance = 0
    
    def run(self):
        while True:
            self.display_menu()
            choice = input("Choose option: ")
            
            if choice == "1":
                self.add_to_cart()
            elif choice == "2":
                self.remove_from_cart()
            elif choice == "3":
                self.update_cart()
            elif choice == "4":
                self.view_cart()
            elif choice == "5":
                self.checkout()
            elif choice == "6":
                self.add_balance()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid option")

# Run program
cart = ShoppingCart()
cart.run()