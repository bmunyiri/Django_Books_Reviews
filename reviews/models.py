from django.db import models
from django.conf import settings


# Create your models here.
class Publisher(models.Model):
    """A Company that publishes books. """
    name = models.CharField(
        max_length=50,
        help_text="The name of the publisher.")
    
    website = models.URLField(
        blank=True,
        help_text="The publisher's website."
    )
    email = models.EmailField(
        blank=True,
        help_text="The publisher's email address."
    )
def __str__(self):
        return self.name


class Book(models.Model):
    """A book published by a publisher. """
    title = models.CharField(
        max_length=70,
        help_text="The title of the book."
    )
    publication_date = models.DateField(
        verbose_name="Date the book was published.",
        help_text="The date the book was published.")
    isbn = models.CharField(
        max_length=20,
        help_text="The ISBN number of the book."
    )
    publisher = models.ForeignKey(
       Publisher,
        on_delete=models.CASCADE,
         )
    contributor = models.ManyToManyField(
        'Contributor',
        through='BookContributor',
          )



def __str__(self):
        return self.title

class Contributor(models.Model):
    """A contributor to a book, e.g. author, editor,
co-author."""
    first_names = models.CharField(
        max_length=50,
        help_text="The name of the contributor."
    )
    last_names = models.CharField(
        max_length=50,  
        help_text="The last name of the contributor."
    )
    email = models.EmailField(
        blank=True,
        help_text="The contributor's email address."
    )

    def __str__(self):
        return f"{self.first_names} {self.last_names}"

class BookContributor(models.Model):
    """A contributor to a book, e.g. author, editor, co-author."""
    class BookContributorRoles(models.TextChoices):
        AUTHOR = 'AUTHOR', 'Author'
        CO_AUTHOR = 'CO_AUTHOR', 'Co-Author'
        EDITOR = 'EDITOR', 'Editor'

    book=models.ForeignKey(Book, on_delete=models.CASCADE)
    contributor = models.ForeignKey(Contributor, on_delete=models.CASCADE)
    role = models.CharField(
        verbose_name="The role this contributor played in the book.", choices=BookContributorRoles.choices, max_length=20,)

    def __str__(self):
        # This will print something like "J.K. Rowling - AUTHOR - Harry Potter"
        return f"{self.contributor} - {self.role} - {self.book}"
    

    
class Review(models.Model):
    content = models.TextField(
        help_text="The Review text.")
    rating = models.IntegerField(
        help_text="The rating the reviewer has given.")
    date_created = models.DateTimeField(
        auto_now_add=True,
        help_text="The date and time the review was created.")
    date_edited = models.DateTimeField(
        null=True,
        help_text="The date and time the review was last edited.")
    creator = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete=models.CASCADE)
    book = models.ForeignKey(
        Book, on_delete=models.CASCADE,
        help_text="The Book that this review is for.")

    def __str__(self):
        return f"Review of {self.book} by {self.creator}"
     
    


