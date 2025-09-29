from django.contrib import admin
from .models import *
from django.contrib.auth.models import Group, User

class IncorrectInline(admin.StackedInline):
    model = Incorrect
    extra = 1


class CorrectAdmin(admin.ModelAdmin):
    list_display = ('word',)
    search_fields = ('word',)

    inlines = [IncorrectInline,]

class IncorrectAdmin(admin.ModelAdmin):
    list_display = ('word', 'correct')
    search_fields = ('word','correct')

admin.site.register(Correct, CorrectAdmin)
admin.site.register(Incorrect, IncorrectAdmin)

admin.site.unregister(Group)
admin.site.unregister(User)

