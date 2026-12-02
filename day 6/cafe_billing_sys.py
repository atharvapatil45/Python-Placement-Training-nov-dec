class Cafe:
    def __init__(self):
        # Menu with numbers: (Item Name, Price)
        self.menu = {
            1: ("Espresso", 120),
            2: ("Cappuccino", 160),
            3: ("Cold Coffee", 180),
            4: ("Sandwich", 140)
        }
        self.total = 0

    def show_menu(self):
        print("--- MENU ---")
        for num, item in self.menu.items():
            print(f"{num}. {item[0]} - Rs {item[1]}")
        print("------------")

    def take_order(self):
        while True:
            choice = input("Enter number 1-4 (or '0' to finish): ")
            
            if choice == "0":
                break
                
            choice = int(choice)  # convert input to number
            
            if choice in self.menu:
                name = self.menu[choice][0]
                price = self.menu[choice][1]
                
                qty = int(input(f"Enter quantity for {name}: "))
                cost = price * qty
                self.total += cost
                print(f"Added! Cost: Rs {cost}\n")
            else:
                print("Invalid number!\n")

    def print_bill(self):
        print("----------------")
        print(f"Total Bill: Rs {self.total}")
        print("----------------")


# Create object and run
my_cafe = Cafe()
my_cafe.show_menu()
my_cafe.take_order()
my_cafe.print_bill()