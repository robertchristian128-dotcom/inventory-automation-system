def get_inventory_data():

    import gspread
    from google.oauth2.service_account import Credentials

# Define scope
    scope = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
]

# Load credentials
    creds = Credentials.from_service_account_file(
        r"C:\Users\HP\Desktop\Inventory Tracker\credentials.json",
        scopes=scope
)
# Authorize client
    client = gspread.authorize(creds)

# Open your Google Sheet
    sheet = client.open("InventoryTracker").sheet1

# Read Data
    data = sheet.get_all_values()

    inventory = []

    # Skip header
    for row in data[1:]:
        if len(row) >= 2 and row[1].strip() != "":
            product = row[0]
            stock = int(row[1])
            inventory.append((product, stock))

    return inventory
