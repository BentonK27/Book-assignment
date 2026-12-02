class Books:
  def __init__(self, book, author):
    self.author = author
    self.book = book
  def books(self):
    print(self.book + " by " + self.author)

b1 = Books("Moby Dick", "Herman Melville")
b2 = Books("Fahrenheit 451", "Ray Bradbury")
b3 = Books("Slaughterhouse Five", "Kurt Vonnegut")

b1.books()
b2.books()
b3.books()
