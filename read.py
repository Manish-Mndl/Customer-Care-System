
def read_products_from_file(filename):
    products = []
    try:
        file = open(filename, 'r')
        for line in file:
                data = line.strip().split(',')
                if len(data) == 5:
                    product = {
                        'name' : data[0],
                        'brand' : data[1],
                        'quantity' : int(data[2]),
                        'cost_price' : float(data[3]),
                        'origin' : data[4]
                        }
                    products.append(product)
        file.close()  
    except FileNotFoundError:
        print("File not found. Please check the filename.")
    return products
