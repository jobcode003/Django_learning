from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=200)   # string column
    content = models.TextField() # large text column
    author=models.CharField(max_length=200,default='Admin')
    created_at = models.DateTimeField(auto_now_add=True)  # auto timestamp
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "my_posts"
class Users(models.Model):
    name=models.CharField(max_length=200)
    age=models.CharField(max_length=200)
    password=models.CharField(max_length=200)

    class Meta:
        db_table="user_data"


    def __str__(self):
        return self.title