import csv
import os
import locale




def format_currency(value):
    return locale.currency(value,grouping=True)


def list_products(products):
    for idx, product in enumerate(products, start=1):
        print(f"{idx:<4}{product['id']:<5}{product['name']:<20}{product['desc']:<30}{format_currency(product['price']):<12}{product['quantity']:<5}")

def view_product(idx,products):
    product = products[idx-1]
    return product

def load_data(filename): 
    products = []           #lista
    
    with open(filename, 'r') as file:       #öppnar en fil med read-rättighet
        reader = csv.DictReader(file)
        for row in reader:
            id = int(row['id'])
            name = row['name']
            desc = row['desc']
            price = float(row['price'])
            quantity = int(row['quantity'])
            
            products.append(
                {                   
                    "id": id,       
                    "name": name,
                    "desc": desc,
                    "price": price,
                    "quantity": quantity
                }
            )
    return products

def Save_data(products, filepath):
    try: 
        with open(filepath, 'w', newline='') as file:
            fieldnames = ['id', 'name', 'desc', 'price', 'quantity']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(products)
            print("Data har sparats.")

    except Exception as error_code:
        print("Något gick fel vid sparandet av data. ")
        
        if isinstance(error_code, OSError) and error_code.errno == 13:
            print("Kolla så att filen inte är öppen i ett annat program.")
        else:
            return print(F"orsak: {error_code}")
        
    
            

def menu():
    print("1. Lista produkter")
    print("2. Visa produkt")
    print("3. Lägg till produkt")
    print("4. Ta bort produkt")
    print("5. Ändra produkt")
    print("6. Avsluta")
    choice = input("Välj ett alternativ: ")
    
    if choice == '1':
        list_products(products) 
    elif choice == '2':
        idx = int(input("Välj produkt (nummer): "))
        product = view_product(idx, products)
        if product:
            print(f"Produkt: {product['name']} | {product['desc']} | {format_currency(product['price'])} | {product['quantity']} st i lager")
        else:
            print("Produkten hittades inte.")
    elif choice == '3':
        name = input("Ange produktnamn: ")
        desc = input("Ange produktbeskrivning: ")
        price = float(input("Ange pris: "))
        quantity = int(input("Ange kvantitet: "))
        new_id = max([p['id'] for p in products]) + 1 if products else 1
        products.append({
            "id": new_id,
            "name": name,
            "desc": desc,
            "price": price,
            "quantity": quantity
        })
        Save_data(products=products, filepath='db_products.csv')
        print("Produkten har lagts till.")
    elif choice == '4':
        try:
            idx = int(input("Välj produkt (nummer) som du vill ta bort: "))
            if idx < 1 or idx > len(products):
                print("Felaktigt produktnummer.")
                return
            product = view_product(idx, products)
            products.remove(product)
            print("Produkten har tagits bort.")
        except (ValueError, IndexError):
            print("Felaktig inmatning eller produkt hittades inte.")
        Save_data(products=products, filepath='db_products.csv')
    elif choice == '5':
        try:
            idx = int(input("Välj produkt (nummer) som du vill ändra: "))
            if idx < 1 or idx > len(products):
                print("Felaktigt produktnummer.")
                return
            product = view_product(idx, products)
            print(f"Ändrar produkt: {product['name']} | {product['desc']} | {format_currency(product['price'])} | {product['quantity']} st i lager")
            name = input(f"Ange nytt namn (nuvarande: {product['name']}): ") or product['name']
            desc = input(f"Ange ny beskrivning (nuvarande: {product['desc']}): ") or product['desc']
            price_input = input(f"Ange nytt pris (nuvarande: {format_currency(product['price'])}): ")
            price = float(price_input) if price_input else product['price']
            quantity_input = input(f"Ange ny kvantitet (nuvarande: {product['quantity']}): ")
            quantity = int(quantity_input) if quantity_input else product['quantity']
            product.update({
                "name": name,
                "desc": desc,
                "price": price,
                "quantity": quantity
            })
            print("Produkten har uppdaterats.")
        except (ValueError, IndexError):
            print("Felaktig inmatning eller produkt hittades inte.")
        Save_data(products=products, filepath='db_products.csv')    
    elif choice == '6':
        Save_data(products=products, filepath='db_products.csv')
        print("Avslutar programmet.")
        
        exit()
            
        


#TODO: hur gör man så funktionen load_data returnerar products istället?
#TODO: gör så man kan se en numrerad lista som börjar på 1.
#TODO: skriv en funktion som returnerar en specifik produkt med hjälp av id
#TODO: skriv en funktion som tar bort en specifik produkt med hjälp av id



locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

products = load_data('db_products.csv')

os.system('cls')




#for i, product in enumerate(products, start=1):    
    #print(f"{i:<4}{product['id']:<5}{product['name']:<20}{product['desc']:<30}{format_currency(product['price']):<12}{product['quantity']:<5}")



#while True:
    #list_products(products)
    
    #idx = int(input("välj nummer"))
    
    #product = view_product(idx,products)
    #print(f"produkt: {product['name']}{product['desc']} {format_currency(product['price'])} {product['quantity']    }")
    #input()
    
    
while True:
    menu()
    input("tryck enter för att fortsätta...")