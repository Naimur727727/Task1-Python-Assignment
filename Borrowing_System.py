
library = {
    "B1": ["Python Basics", "John Smith", 3],
    "B2": ["Data Structures", "Alice Brown", 2],
    "B3": ["Machine Learning", "David Lee", 1]
}
borrow_records = {}

def borrow_book(student_name, book_id):
    if book_id not in library:
        print("Book does not exist.")
        return

    title, author, copies = library[book_id]

    if copies > 0:
        library[book_id][2] -= 1
   
        if student_name in borrow_records:
            borrow_records[student_name].append(book_id)
        else:
            borrow_records[student_name] = [book_id]

        print(f"{student_name} successfully borrowed '{title}'")
    else:
        print("Book is not available.")


def show_library():
    print("\nCurrent Library Stock:")
    for book_id, details in library.items():
        print(book_id, "-", details)


def show_borrow_records():
    print("\nBorrow Records:")
    for student, books in borrow_records.items():
        print(student, "borrowed:", books)

borrow_book("Rahim", "B1")
borrow_book("Karim", "B3")
borrow_book("Rahim", "B3")

show_library()
show_borrow_records()