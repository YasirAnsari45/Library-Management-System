class Library:
    def __init__(self,name,book):
        self.name=name
        self.books=book
        self.lendBooks={}
        print(f'{self.name} library successfully created')

    def display(self):
        print(f'Books available in {self.name}')
        print("Book \t Count")
        for b,c in self.books.items():
            print(b, "\t", c)

    def lendBook(self,book,user):
        if (book in self.books) and (self.books[book]==0):
            print("This book is already taken by someone else")
        elif (book in self.books) and (book not in self.lendBooks):
            self.lendBooks[book] = [user]
            self.books[book] -= 1
            print(f'{user}, now you can take {book}')
        elif (book in self.books):
            if user in self.lendBooks[book]:
                print(f'{user}, you already took this book')
            else:
                self.lendBooks[book].append(user)
                self.books[book] -= 1
                print(f'{user}, now you can take {book}')
        else:
            print("This book is not available in the library")

    def addBook(self,book,count):
        if book in self.books:
            self.books[book] += count
        else:
            self.books[book] = count
        print(f'{book} added successfully')

    def issuedBooks(self):
        if self.lendBooks:
            print("Issued Books:")
            for book,users in self.lendBooks.items():
                print(f"{book} → {', '.join(users)}")
        else:
            print("No books have been issued")

    def returnBook(self,book,user):
        if (book in self.lendBooks) and (user in self.lendBooks[book]):
            self.lendBooks[book].remove(user)
            self.books[book] += 1
            if len(self.lendBooks[book]) == 0:
                del self.lendBooks[book]
            print("Returned successfully")
        else:
            print("Invalid return request")


library = Library("Mumbai Coding Club",
                  {'Physics':3,'Chemistry':2,'Biology':2,'Mathmatics':3,'History':4,'English':2})

while True:
    print("\n------------------------------------")
    print(f"Welcome to {library.name}")
    print("1. Display Books")
    print("2. Lend a Book")
    print("3. Add a Book")
    print("4. Return Book")
    print("5. Issued Books")
    print("6. Exit")

    option = int(input("Choose option: "))

    if option == 1:
        library.display()
    elif option == 2:
        book = input("Enter book name: ")
        user = input("Enter your name: ")
        library.lendBook(book,user)
    elif option == 3:
        book = input("Book name to add: ")
        count = int(input("Count: "))
        library.addBook(book,count)
    elif option == 4:
        book = input("Book to return: ")
        user = input("Your name: ")
        library.returnBook(book,user)
    elif option == 5:
        library.issuedBooks()
    elif option == 6:
        print("Thanks for visiting!")
        break
