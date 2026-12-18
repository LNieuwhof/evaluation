import json
import os


'''
- Add products.
- Update stock quantities.
- Delete products.
- Search by product name.
- Show products with stock below 5.
- Calculate total inventory value.
- Save and load JSON.
'''
path = ("testing/inventory.json")

# inventories = [
#             {"product":"dinky","sku":123456,"catagory":"toys"},
#             {"product":"doll","sku":9979798,"catagory":"toys"},
#             {"product":"shoe","sku":768587578,"catagory":"shoes"}
# ]
# with open(path,"w") as file:
#     json.dump(inventories, file, indent=2) 

menu_selection = ("Add","Update sku","Delete","Search product","Calculate","EXIT")

with open(path,"r") as file:
    inventories = json.load(file)

def menu():
    print("")
    print("="*20)
    print("  Inventory system")
    print("="*20)
    for i,m in enumerate(menu_selection, start=1):
        print(i,m)
    print("="*20)


def add_products():
    product_add = input("Please name the product to add :")
    sku_add = input("Please add the sku :")
    catagory_add = input("Please add catagory :")
    inventories.append({"product":product_add, "sku":sku_add, "catagory": catagory_add})

def updatesku():
    product = input("Please enter product :")
    new_sku = input("Please enter new sku :")

    for items in inventories:
        if product == items["product"]:
            items["sku"] = new_sku 

def del_products():
    global inventories
    delproduct= input("Please enter procduct to delete :")
    inventories = [i for i in inventories if i["product"] != delproduct]


while True:
    menu()
    select = input("Select optiom .. : ")
    if int(select) in [6]:
        break
    if int(select) in [1]:
        add_products()
    if int(select) in [2]:
        updatesku()
    if int(select) in [3]:
        del_products()
    if int(select) in [4]:
        ...
    if int(select) in [5]:
        ...

print(inventories) 