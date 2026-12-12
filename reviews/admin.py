from django.contrib import admin
from .models import Publisher, Book, Contributor, BookContributor, Review


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # This creates a tuple of the field names you want to show as columns
    list_display = ('title', 'isbn', 'publication_date', 'publisher')
    search_fields = ('title', 'isbn')
    list_filter = ('publisher', 'publication_date')

    def str(self):
        return f"{self.title} ,{self.isbn}"


admin.site.register(Publisher)
admin.site.register(Contributor)
admin.site.register(BookContributor)
admin.site.register(Review)
