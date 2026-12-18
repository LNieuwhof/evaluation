import json
from modules.init import pause, clear

with open('bookingsystem/booking.json', 'r') as file:
    booking = json.load(file)


while True:

    print(f"{'=' * 20}\n  Booking system\n{'=' * 20}")
    for i, book in enumerate(booking, start=1):
        print(f'{i}. {book["name"]} {book["price"]} {book.get("free")}')
    print(f"{'=' * 20}")

    try:
        choice = int(input('Select 1.list 2.Add 3.Search 4.Delete 5.Exit : '))
        print("")
        if choice in [5]:
         break
        elif choice in [1]:
            for i, book in enumerate(booking, start=1):
                print(f'{i}. {book["name"]} {book["price"]} {book.get("free")}')
            pause()
        elif choice in [2]:
            n1 = input("New name:")
            n2 = input("New price:")
            n3 = input("Available:")
            booking.append({
                "name": n1,
                "price": n2,
                "free": n3
            })
        elif choice in [3]:
            select = input("Enter roomm for search: ")
            for i, book in enumerate(booking, start=1):
                if select == book["name"]:
                 print(f'{i}. {book["name"]} {book["price"]} {book.get("free")}')
                 pause()
        elif choice in [4]:
            select = input("Enter room to delete: ")
            for i, book in enumerate(booking):
                if select == book["name"]:
                    booking.pop(i)
                    print(f'{book["name"]} deleted successfully!')
                    pause()

    
    except Exception:
       break