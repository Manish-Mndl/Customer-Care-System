from read import read_products_from_file
from write import save_products_to_file
from operations import display_products, process_sale, handle_restocking

def main():
    filename = 'products.txt'

    while True:
        print("\n***************** WeCare Menu *****************")
        print("1. Display products")
        print("2. Make a sale")
        print("3. Restock Product(Coming Soon)")
        print("4. Exit")

        choice = input("Enter your choice (1-4):")
        
        if choice == "1":
            #display the products again when option 1 is chosen
            product_list = read_products_from_file(filename)
            if product_list:
                display_products(product_list)

        elif choice == "2":
            #handle make a sale
            product_list = read_products_from_file(filename)
            if product_list:
                process_sale(product_list)
                save_products_to_file(filename, product_list)

        elif choice == "3":
            #handle restocking a product
            product_list = read_products_from_file(filename)
            if product_list:
                handle_restocking(product_list)
                save_products_to_file(filename, product_list)

        elif choice == "4":
            print("Thank you for using WeCare System.")
            break

        else:
            print("Invalid input. Please enter 1 - 4.")
            

#Run the program
main()
