# Django_Books_Reviews

## 📸 Screenshots

Here are some screenshots of the application in action:

### Home Page
![Home Page](screenshots/## 📸 Screenshots

Here are some screenshots of the application in action:

### Create an entry into the database table by way of Django's command-line shell
![Home Page](screenshots/Publisher_model_instance..png)
### Creating records for a many-to-one relationship in Django's command-line shell
```
>>> from reviews.models import Book, Publisher
>>> publisher = Publisher.objects.get(name='Falcon Fiction')
>>> from datetime import date
>>> book = Book.objects.create(
>>> title="Advanced Deep Learning with Keras",
>>> publication_date=date(2018, 10, 31),
>>> isbn="9781788629416",
>>> publisher=publisher)
```
![Home Page](screenshots/new_book.png)
