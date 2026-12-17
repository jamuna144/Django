from django.db import models

# Create your models here.
class Todolist(models.Model):
    title = models.CharField(max_length=100)               # title – Stores the title of the task., CharField – Stores short text or characters., max_length=100 – Allows a maximum of 100 characters.  
    description = models.TextField()                       # description – Stores details about the task.,  TextField – Stores longer text.
    created_at = models.DateTimeField(auto_now_add=True)   # created_at – Stores the date and time when the task is first created.,  DateTimeField – Stores date and time., auto_now_add=True – Automatically saves the creation date and time once the object is created.
    updated_at = models.DateTimeField(auto_now=True)       # updated_at – Stores the date and time when the task is last updated.,  DateTimeField – Stores date and time., auto_now=True – Automatically updates the field with the current date and time whenever the object is saved.
    is_completed = models.BooleanField(default=False)      # is_completed – Indicates whether the task is completed or not.,  BooleanField – Stores True or False values., default=False – Sets the default value to False (not completed).
    time =  models.CharField(max_length=100, default='')  # time – Stores the time associated with the task., CharField – Stores short text or characters., max_length=100 – Allows a maximum of 100 characters., default='' – Sets the default value to an empty string.
    

    def __str__(self):
        return f"{self.title} - Completed: {self.is_completed}"