#Function to display product details in tabular format

import datetime

def display_products(products):
    print("Available Products at WeCare")
    print("=" * 80)
    print("Product Name         Brand          Quantity    Cost Price(Rs.)  Origin")
    print("_" * 80)
    for product in products:
        name = product['name']
        brand = product['brand']
        quantity = str(product['quantity'])
        cost_price = str(product['cost_price'])
        origin = product['origin']
        print(name + " " *(20 - len(name)) +
              brand + " " *(18 - len(brand)) +
              quantity + " " *(10 - len(quantity)) +
              cost_price + " " *(17 - len(cost_price)) +
              origin)
    print("=" * 80)

#Function to handle Buy 3 get 1 Free sale
def process_sale(products):  #Function to handle sales
    customer_name = input("Enter customer name: ")
    display_products(products)

    while True:    
        product_name = input("Enter the product name to sell: ")
        found = False

        for product in products:
            if product['name'].lower() == product_name.lower():
                found = True
                try:
                    quantity = int(input("Enter quantity to sell:"))
                    if quantity <= 0:
                        print("Quantity must be greater than zero.")
                        return
                    if quantity > product['quantity']:
                        print("Not enough stock available.")
                        return
                    free_items = quantity // 3
                    total_items = quantity + free_items
                    selling_price = product['cost_price'] * 2
                    total_amount = quantity * selling_price

                    product['quantity'] -= total_items

                    now = datetime.datetime.now()
                    filename = "invoice_" + customer_name.replace(" ", "_") + "_" + now.strftime("%Y%m%d%H%M%S") + ".txt"
                    file = open(filename, "w")
                    file.write("Invoice for " + customer_name + "\n")
                    file.write("Date:" + str(now) + "\n\n")
                    file.write("Product: " + product['name'] + "\n")
                    file.write("Brand:" + product['brand'] + "\n")
                    file.write("Quantity Bought: " + str(quantity) + "\n")
                    file.write("Free Items: " + str(free_items) + "\n")
                    file.write("Total Amount (Rs.): " + str(total_amount) + "\n")
                    file.close()

                    print("\n--- Invoice ---")
                    print("Customer Name:", customer_name)
                    print("Product:", product['name'])
                    print("Quantity Bought:", quantity)
                    print("Free Items:", free_items)
                    print("Total Amount (Rs.):", total_amount)
                    print("Invoice saved as", filename)

                except ValueError:
                    print("Invalid input. Enter a number.")
                return

        if not found:
            print("Product not found.")

#Function to handle restockings from suppliers
def handle_restocking(products):
    supplier_name = input("Enter supplier/vendor name: ")
    display_products(products)

    while True:  
        product_name = input("Enter the product name to restock: ")
        found = False

        for product in products:
            if product['name'].lower() == product_name.lower():
                found = True
                try:
                    restock_qty = int(input("Enter quantity to add: "))
                    if restock_qty <=0:
                        print("Quantity must be greater than zero.")
                        return

                    change_price = input("Is the cost price changing? (yes/no): ").lower()
                    if change_price == "yes":
                        new_price = float(input("Enter new cost price"))
                        product['cost_price'] = new_price

                    product['quantity'] += restock_qty

                    now = datetime.datetime.now()
                    filename = "restock_" + supplier_name.replace(" ","_") + "_" + now.strftime("%Y%m%d%H%M%S")+ ".txt"
                    file = open(filename, "w")
                    file.write("Restock Invoice\n")
                    file.write("Supplier:" + supplier_name + "\n")
                    file.write("Date:" + str(now) + "\n\n")
                    file.write("Product: " + product['name'] + "\n")
                    file.write("Brand: " + product['brand']+ "\n")
                    file.write("Quantity Restocked: " + str(restock_qty)+ "\n")
                    file.write("New Cost Price: " + str(product['cost_price']) + "\n")
                    file.write("Total Cost (Rs.): " + str(product['cost_price']* restock_qty) + "\n")
                    file.close()

                    print("Restock invoice saved as", filename)

                except ValueError:
                    print("Invalid input. Please enter a number.")
                return

        if not found:
            print("Product not found.")
