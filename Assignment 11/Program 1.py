class Publication:
    def __init__(self, name):
        self.name = name

class Magazine(Publication):
    def __init__(self, name, chief):
        super().__init__(name)
        self.chief = chief

    def print_information(self):
        print(f"Magazine: {self.name}")
        print(f"Chief editor: {self.chief}")

class Book(Publication):
    def __init__(self, name, author, page_number):
        super().__init__(name)
        self.author = author
        self.page_number = page_number

    def print_information(self):
        print(f"Book: {self.name}")
        print(f"Author: {self.author}")
        print(f"Page count: {self.page_number}")

donald_duck = Magazine("Donald Duck", "Aki Hyyppä")
compartment = Book("No.6","Rosa Liksom", 192)

donald_duck.print_information()
compartment.print_information()