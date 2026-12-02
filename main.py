class Books:
  def __init__(self, book, author):
    self.author = author
    self.book = book
  def book(self):
    print(self.book + "by" + self.author)

b1 = Book("Moby Dick", "Herman Melville")
b2 = Book("Fahrenheit 451", "Ray Bradbury")
b3 = Book("Slaughterhouse Five", "Kurt Vonnegut")
