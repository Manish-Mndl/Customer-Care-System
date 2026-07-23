
def save_products_to_file(filename, products):#Function to save upadated product data to file
    try:
        file = open(filename, 'w')
        for p in products:
            line  = p['name'] + ',' + p['brand'] + ',' + str(p['quantity']) + ',' + str(p['cost_price']) + ',' + p['origin'] + '\n'
            file.write(line)
        file.close()
    except:
        print("Error while writing to product file.")
