from sheets_reader import get_inventory_data
from email_sender import send_email
from config import LOW_STOCK_LIMIT

inventory = get_inventory_data()

low_stock = []

for product, stock in inventory:
    if stock < 10:
        low_stock.append((product, stock))

print("low stock items:", low_stock)      


# Build message properly
if low_stock:
    message = "⚠️ Low Stock Alert:\n\n"

    for product, stock in low_stock:
        message += f"{product}: {stock} left\n"

else:
    message = "✅ All stock levels are good"



send_email(message)

print("Email sent successfully")

with open("log.txt", "a") as f:
    f.write("Script started\n")

with open("log.txt", "a") as f:
    f.write("Email sent successfully\n")    

from datetime import datetime

with open("log.txt", "a") as f:
    f.write(f"{datetime.now()} - Script started\n")