import random
import replit



def TypeAnythingToContinue():
  input("\nType anything to continue...")
  replit.clear()

class LibraryCatalog:
  def __init__(self):
    self.occupiedISBNs = []
    self.bookList = []
  
  def GenerateNewISBN(self):
    newISBN = 0
  
    while True:
      newISBN = random.randint(1000000, 9999999)
      isAvailable = True
      
      for isbn in self.occupiedISBNs:
        if (isbn == newISBN):
          isAvailable = False
  
      if (isAvailable):
        break
  
      # should implement a catch if 1000000-9999999 are all taken; not necessary for this scenario
  
    
    self.occupiedISBNs.append(newISBN)
    return newISBN
  
  def AddBook(self, title, author):
    isbn = self.GenerateNewISBN()
    book = Book(title, author, isbn)
    self.bookList.append(book)

    print(f"\nSuccessfully added {book.GetInfo()}")
    TypeAnythingToContinue()
  
  def RemoveBook(self, isbn):
    for book in self.bookList:
      if (book.isbn == isbn):
        print(f"\nSuccessfully removed {book.GetInfo()}")

        self.bookList.remove(book)

        TypeAnythingToContinue()
        return

    print(f"Could not find a book with ISBN: {isbn} ")
    TypeAnythingToContinue()   
  
  def SearchForBook(self, title):
    booksFound = 0
    for book in self.bookList:
      if (book.title == title):
        booksFound += 1
        print(f"\n{book.GetInfo()}")

    if (booksFound == 0):
      print(f"Could not find any books with title: '{title}'")
      
    TypeAnythingToContinue()
    
  def ListAllBooks(self):
    if (len(self.bookList) == 0):
      print("You have not added any books yet!")
      TypeAnythingToContinue()
    else:
      for book in self.bookList:
        print(book.GetInfo())
        
      TypeAnythingToContinue()


class Book:
  def __init__(self, title, author, isbn):
    self.title = title
    self.author = author
    self.isbn = isbn

  def GetInfo(self):
    return f"'{self.title}', by: {self.author} | ISBN: {self.isbn}"




library = LibraryCatalog()

def Update():
  replit.clear()
  print("-------------------------")
  print("1. Add a new Book        ")
  print("2. Search for a Book     ")
  print("3. Remove a Book         ")
  print("4. Display all Books     ")
  print("-------------------------")

  userChoice = int(input("\nChoose an option: "))
  print("\n")

  if (userChoice == 1):
    title = input("Please enter the book's title: ")
    author = input("Please enter the book's author: ")

    library.AddBook(title, author)

  elif (userChoice == 2):
    title = input("Please enter the book's title: ")

    library.SearchForBook(title)

  elif (userChoice == 3):
    isbn = -1
    
    isbnInput = input("Please enter the book's ISBN number: ")
    

    try:
      isbn = int(isbnInput)
    except ValueError:
      print("\nPlease enter a valid ISBN number (no letters!)")
      TypeAnythingToContinue()
      return

    if (isbn < 1000000 or isbn > 9999999):
      print("\nSorry, an ISBN number must be between 1000000 - 9999999")
      TypeAnythingToContinue()
    else:
      library.RemoveBook(int(isbnInput))


  elif (userChoice == 4):
    library.ListAllBooks()

  else:
    print("Please choose a value 1-4.")
    TypeAnythingToContinue()


while True:
  Update()

