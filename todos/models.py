from django.db import models

# Create your models here.
class Todo(models.Model):
   title = models.CharField(max_length=50)
   description = models.TextField()
   completed = models.BooleanField(default=False)
   # this will save the time the data was imputed
   created = models.DateTimeField(auto_now_add=True)
   # this will save the time the data was updated
   updated = models.DateField(auto_now=True)

   def __str__(self):
        return(self.title)
