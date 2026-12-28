book={
    "title" : "Python Basics",
    "author" : "ali",
    "price" : 1200,
    "pages" : 250,
}
print(book)
print(book["title"])
print(book.keys())
print(book.values())
book["price"]=1500
book["Publisher"]="OXFORD"
book.pop("pages")
print(book)
print(len(book))
