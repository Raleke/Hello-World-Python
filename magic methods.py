class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages


    def __str__(self):
        return f"Title: {self.title} by author {self.author}"

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        return self.num_pages > other.num_pages

    def __add__(self, other):
        return f"{self.num_pages + other.num_pages} pages"

   #checking for a keyword
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author

    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f" key '{key}' not found"


book1 = Book("The Oblivion", "Ugo.c.Ugo", 1098)
book2 = Book("The Obnoxious Narcisst", "Wendy Bahner", 986)
book3 = Book("The  Art of war", "Sun Tzu", 546)

print(book2)
print(book1 == book2)
print(book1 == book3)
print(book2 < book3)
print(book2 > book3)
print(book2 + book3 )
print("c" in book1)

print(book3['title'])
print(book3['author'])
print(book2['num_pages'])
print(book2['audio'])