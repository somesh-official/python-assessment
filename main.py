import csv 
restock_items=[]
with open ('data.csv','r') as file:
    reader=csv.DictReader(file)

    for row in reader:
        threshold=int(row['threshold']) 
        item=row['item']
        quantity=int(row['quantity'])

        if quantity<threshold:
            restock_items.append(row)

print("Items that need to be restocked:")

if restock_items:
    for item in restock_items:
        print(f"Item: {item['item']}, Quantity: {item['quantity']}, Threshold: {item['threshold']}")
else:
    print("No items need restocking.")

with open("restock_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Item", "Quantity", "Threshold"])

    for item in restock_items:
        writer.writerow([
            item["item"],
            item["quantity"],
            item["threshold"]
        ])
        
if restock_items:
    print("\nRestock report has been saved as restock_report.csv")


