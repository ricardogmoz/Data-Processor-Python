import csv
import json

with open('data/sales.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)

    total_sales = 0
    sales_product = {}

    print("--- Ventas por Producto ---")
    for row in reader:
        product = row["Product"]
        quantity = int(row["Quantity"])
        price = float(row["Price"])
        total_sales_product = quantity * price
        print(row["Product"], total_sales_product)
        
        total_sales += total_sales_product

        if product not in sales_product:
            sales_product[product] = 0

        sales_product[product] += total_sales

    print("")
    print("--- Venta total ---")    
    print(total_sales)

    json_print = json.dumps(row)
    print(json_print)



