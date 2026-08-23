
inventory = {
    "item_1": {"product": "milk", "price": 200, "stock": 20},
    "item_2": {"product": "sugar", "price": 20, "stock": 30},
    "item_3": {"product": "bread", "price": 400, "stock": 10},
    "item_4": {"product": "garri", "price": 1000, "stock": 15},
}

print("-" * 48)
print()
print("-" * 10 + " Welcome to Iya Meta's Shop Assistant " + "-" * 10)
print()
print("-" * 48)


def display_inventory(inventory):
   
    for outer_key, innner_dict in inventory.items():
        for inner_key, inner_value in innner_dict.items():
            print(f"{inner_key:<12} - #{inner_value:<8}")
        print()
        print("----------------------")
        print()
        
        

print(display_inventory(inventory))
    


cart = []

def add_to_cart(item, qty):
    stock = inventory[item].get("stock")
    price = inventory[item].get("price")
    product = inventory[item].get("product")
    if stock >= qty:
        cart.append({"item":item, "product":product,"qty":qty,"price":price})
    else:
        print(f"Insufficient Quantity for {product}")

add_to_cart("item_2",5)
add_to_cart("item_3",3)
print(cart)
    

def remove_from_cart(item, qty):
    for entry in cart:
        if entry["item"] == item:
            if entry["qty"] > qty:
                entry["qty"] -= qty
            elif entry["qty"] == qty:
                cart.remove(entry)
            else:
                print(f"Only {entry['qty']} of {item} in cart, can't remove {qty}")
            return
    print(f"{item} not found in cart")

remove_from_cart("item_2", 2)
print(cart)

def clear_cart():
    cart.clear()
    
#clear_cart()

#print(cart)


def get_sub_total():
    sub_total = 0    
    for entry in cart:
        item_price = entry["price"]
        item_qty = entry["qty"]
        item_total = item_price * item_qty
        sub_total += item_total
        
    return sub_total    


def get_discount():
    sub_total = 0
    discount_rate = 0.1
    discount = 0
    
    for entry in cart:
        item_price = entry["price"]
        item_qty = entry["qty"]
        item_total = item_price * item_qty
        sub_total += item_total
        
    if sub_total >= 1000:
        discount = sub_total * discount_rate
    
    return discount

def get_cust_change(amount_paid, total):
    change = 0
    if amount_paid > total:
        change = amount_paid - total 
    return change



def print_receipt():    
    print("=" * 48)
    print()
    print("=" * 10 + " Welcome to Iya Meta's Shop Assistant " + "-" * 10)
    print()
    print("=" * 48)
    
    print("------ Receipt -------")
    print(f"Product\t Qty\t Price\t Total\n")
    
    item_list = ""
    
    for entry in cart:
        item_list += f"{entry["product"]}\t {entry["qty"]}\t {entry["price"]}\t {entry["qty"] * entry["price"]}\n"
    sub_total = get_sub_total()
    discount = get_discount()
    
    print(sub_total)
    print(discount)
    
    item_list += f"Subtotal \t \t \t {sub_total}\n"
    item_list += f"Discount \t \t \t {discount}\n"
    item_list += f"Grand Total \t \t \t {sub_total - discount}"
        
    return item_list

item_list = print_receipt()
print(item_list)


def reduce_inventory():    
        for entry in cart:
            item_qty = entry["qty"]
            item = entry["item"]
            inventory[item]["stock"] = inventory[item]["stock"] - item_qty
    

def check_out(amount_paid):
    sub_total = get_sub_total()
    discount = get_discount()
    cart_total = sub_total - discount
    if amount_paid > cart_total:
        get_cust_change(amount_paid, cart_total)
    print_receipt()
    reduce_inventory()
    clear_cart()    
    
        

# cash = int(input("Add Your Cash? "))
    
    
    
