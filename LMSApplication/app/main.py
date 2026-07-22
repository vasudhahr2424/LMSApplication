from library.library import Library
def main():
    library=Library("City Library")
    while True:
        print("\n---Library Menu--")
        print("1.Add book")
        print("2.List Books")
        print("3.search Books")
        print("4.Add Members")
        print("5.List Members")
        print("6.Borrow Book")
        print("7.Return Book")
        print("0.Exit")
        choice=input("Enter choice:").strip
        if choice=="1":
            book_id=int(input("Book ID:")) 
            title=input("Title:")
            author=input("Author:")
            qty=int(input("Quantity"))
            library.add_Book(book_id,title,author)
        elif choice=="2":
            for book in library.list_books():
             print(book)
        elif choice=="3":
            q=input("search title:")
            results=library.search_books(q)
            for book in results:
                print(book)
        elif choice=="4":
            number_id=int(input("Member ID :"))
            name=input("Name: ")
            library.add_member(member_id,name)
        elif choice=="5":
            for member in library.list_member():
                print(member)
        elif choice=="6":
            member_id=int(input("Member ID: ")) 
            book_id=int(input("Book ID: "))
            if library.borrow_book(member_id,book_id):
                print("Borrowed successfully")
            else:
                print("Borrow failed ")
        elif choice=="7":
            member_id=int(input("Member ID: "))
            book_id=int(input("Book ID:"))
            if library.return_book(member_id,book_id):
                print("Returned successfully")
            else:
                print("Return failed")
        elif choice=="0": 
            break
        else:
            print("Invalid choice")
if __name__=="__main__":
   main()