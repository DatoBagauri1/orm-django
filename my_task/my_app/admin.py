from django.contrib import admin

from my_app.models import Book,Movie,Website

admin.site.register(Book)
admin.site.register(Movie)
admin.site.register(Website)

