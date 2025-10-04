from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
    copies = models.IntegerField(default=1)
    published_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title

class Member(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    membership_type = models.CharField(max_length=20, default="basic")

    def __str__(self):
        return self.name

class Borrow(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=10, default="borrowed")  # borrowed / returned

    def __str__(self):
        return f"{self.member.name} -> {self.book.title}"
