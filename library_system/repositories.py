from abc import ABC, abstractmethod
from typing import List, Dict
from datetime import datetime
from models import Book, Member, Loan


class BookRepository(ABC):
    @abstractmethod #Any class that inherits from this MUST implement these methods
    def add(self, book: Book) -> None: #book : Book = type hint saying "this parameter should be a Book object"
        pass

    @abstractmethod
    def get_by_id(self, book_id: str) -> Book:
        pass

    @abstractmethod
    def update(self, book: Book) -> None:
        pass

    @abstractmethod
    def list_all_books(self) -> List[Book]:
        pass

class MemberRepository(ABC):
    @abstractmethod
    def add(self, member: Member):
        pass

    @abstractmethod
    def get_by_id(self, member_id: str) -> Member:
        pass

    @abstractmethod
    def list_all_members(self) -> List[Member]:
        pass

class LoanRepository(ABC):
    @abstractmethod
    def add(self, loan: Loan):
        pass

    @abstractmethod
    def get_by_id(self, loan_id: str) -> Loan:
        pass

    @abstractmethod
    def update(self, loan: Loan) -> None:
        pass

    @abstractmethod
    def list_all_loans(self) -> List[Loan]:
        pass

class InMemoryBookRepository(BookRepository): #Concrete Implementation

    def __init__(self):
        self.__book : Dict[str, Book] = {} #self.__book = {}

    def add(self, book: Book) -> None:
        self.__book[book.book_id] = book #book.book_id means Book object's book id

    def get_by_id(self, book_id: str) -> Book:
        return self.__book.get(book_id)


    def update(self, book: Book) -> None:
        self.__book[book.book_id] = book


    def list_all_books(self) -> List[Book]:
        return list(self.__book.values())


class InMemoryMemberRepository(MemberRepository):

    def __init__(self):
        self.__member : Dict[str, Member] = {}

    def add(self, member: Member):
        self.__member[member.member_id] = member

    def get_by_id(self, member_id: str) -> Member:
        return self.__member.get(member_id)

    def list_all_members(self) -> List[Member]:
        return list(self.__member.values())


class InMemoryLoanRepository(LoanRepository):

    def __init__(self):
        self.__loans : Dict[str, Loan] = {}

    def add(self, loan: Loan):
        self.__loans[loan.loan_id] = loan

    def get_by_id(self, loan_id: str) -> Loan:
        return self.__loans.get(loan_id)

    def update(self, loan: Loan) -> None:
        self.__loans[loan.loan_id] = loan

    def list_all_loans(self) -> List[Loan]:
        return list(self.__loans.values())



class TextFileBookRepository(BookRepository):
    def __init__(self, filename:str = "books.txt"):
        self.filename = filename

    def save_books(self, books:Dict[str, Book]):
        with open(self.filename, "w") as f: #context manager
            for book in books.values():
                f.write(f"{book.book_id}|{book.title}|{book.author}|{book.year}|{book.book_lend_member_id}\n")

    def load_books(self) -> Dict[str, Book]:
        books = {}
        try:
            with open(self.filename, "r") as f:
                for book_line in f:
                    book_line = book_line.strip()
                    data = book_line.split("|")
                    if len(data) == 5:
                        book_id, title, author, year, book_lend_id = data # data unpack
                        #book_id, title, author, year, book_lend_id = book_line.split("|")
                        books[book_id] = Book(book_id,
                                              title,
                                              author,
                                              year,
                                              book_lend_id if "None" not in book_lend_id else None)
        except FileNotFoundError:
            pass
        return books


    def add(self, book: Book) -> None:
        books : Dict[str, Book] =  self.load_books()
        books[book.book_id] = book
        self.save_books(books)

    def get_by_id(self, book_id: str) -> Book:
        books = self.load_books()
        return books.get(book_id)

    def update(self, book: Book) -> None:
        books: Dict[str, Book] = self.load_books()
        books[book.book_id] = book
        self.save_books(books)

    def list_all_books(self) -> List[Book]:
        books = self.load_books()
        return list(books.values())


class TextFileMemberRepository(MemberRepository):

    def __init__(self, filename: str = "Member.txt"):
        self.filename = filename

    def save_members(self, members : Dict[str, Member]):
        with open(self.filename, "w") as f:
            for member in members.values():
                f.write(f"{member.member_id}|{member.name}\n")

    def load_members(self) -> Dict[str, Member]:
        members = {}
        try:
            with open(self.filename, "r")as f:
                for line in f:
                    line = line.strip()
                    data = line.split("|")
                    if len(data) == 2:
                        member_id, name = data
                        members[member_id] = Member(member_id,
                                                name)
        except FileNotFoundError:
            pass
        return members




    def add(self, member: Member):
        members : Dict[str, Member] = self.load_members()
        members[member.member_id] = member
        self.save_members(members)

    def get_by_id(self, member_id: str) -> Member:
        members = self.load_members()
        return members.get(member_id)

    def list_all_members(self) -> List[Member]:
        members = self.load_members()
        return list(members.values())



class TextFileLoanRepository(LoanRepository):

    def __init__(self, filename: str = "loans.txt"):
        self.filename = filename

    def save_loans(self, loans: Dict[str, Loan]):
        with open(self.filename, "w") as f:
            for loan in loans.values():
                f.write(f" {loan.loan_id}|{loan.member_id}|{loan.book_id}|{loan.borrowed_at}|{loan.returned_at}\n")

    def load_loans(self) -> Dict[str, Loan]:
        loans = {}
        try:
            with open(self.filename, "r") as f: #alies
                for line in f:
                    line = line.strip()
                    data = line.split("|")
                    if len(data) == 5:
                        loan_id, member_id, book_id, borrowed_at, returned_at = data
                        loans[loan_id] = Loan(loan_id,
                                              member_id,
                                              book_id,
                                              datetime.fromisoformat(borrowed_at),
                                              datetime.fromisoformat(returned_at) if "None" not in returned_at else None)

        except FileNotFoundError:
            pass
        return loans

    def add(self, loan: Loan):
        loans = self.load_loans()
        loans[loan.loan_id] = loan
        self.save_loans(loans)

    def get_by_id(self, loan_id: str) -> Loan:
        loans = self.load_loans()
        return loans.get(loan_id)

    def update(self, loan: Loan) -> None:
        loans = self.load_loans()
        loans[loan.loan_id] = loan
        self.save_loans(loans)

    def list_all_loans(self) -> List[Loan]:
        loans = self.load_loans()
        return list(loans.values())


#CRUD - CREATE, READ , UPDATE, DELETE

if __name__ == '__main__':
    test_text_book_repository = TextFileBookRepository()

    books = {"001": Book("001", "sherlock", "arthor", "2025"),
             "002": Book("002", "damiungrr", "onke", "2026")}
    test_text_book_repository.save_books(books)
    print(test_text_book_repository.load_books())

    test_member_repository = TextFileMemberRepository()
    members = {"001" : Member("001", "amal"),
               "002" : Member("002", "Kamal")}
    test_member_repository.save_members(members)
    print(test_member_repository.load_members())


    test_loan_repository = TextFileLoanRepository()


    loans = {"001" : Loan("001", "001", "001", "2025-05-17"),
             "002" : Loan("002", "002", "002", datetime.now())}
    test_loan_repository.save_loans(loans)
    print(test_loan_repository.load_loans())

