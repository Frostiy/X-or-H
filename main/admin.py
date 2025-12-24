from django.contrib import admin
from django.contrib.admin import ModelAdmin
from main.models import *

class IncorrectInline(admin.StackedInline):
    model = Incorrect
    extra = 1


class CorrectAdmin(ModelAdmin):
    inlines = [IncorrectInline]

class IncorrectAdmin(ModelAdmin):
    pass

admin.site.register(Correct, CorrectAdmin)
admin.site.register(Incorrect, IncorrectAdmin)