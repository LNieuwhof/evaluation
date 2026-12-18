'''
Testing
'''
# import json
# with open("testing/book.json","r") as file:
#     books = json.load(file)

# def save():
#     with open("testing/book.json","w") as file:
#         json.dump(books,file, indent=2)
import json

with open("testing/book.json","r") as file:
    books = json.load(file)


def save():
    """Function printing python version."""
    with open("testing/book.json","w") as file:
        json.dump(books, file, indent=2)



for book in books:
    if book["writer"] == "Lelik":
        book["writer"] = "beautyful"


books.append({"title": "Brood","writer":"me","type":"action"})
books.append({"title": "Computer","writer":"Lelik","type":"Roman"})
#books.remove({"title": "Brood","writer":"me","type":"action"})
for b in books:
    if b["title"] == "Brood":
        books.remove(b)

save()

for book in books:
    print(book["title"])
