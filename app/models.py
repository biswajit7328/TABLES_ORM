from django.db import models

class Topic(models.Model):
    Topic_name=models.CharField(max_length=100,primary_key=True)
    Descriptions=models.TextField(null=True)
    Created_date=models.DateField(null=True)
    Status=models.CharField(max_length=20,null=True)
    
class Webpage(models.Model):
    Topic_name=models.ForeignKey(Topic,on_delete=models.CASCADE)
    name=models.CharField()
    url=models.URLField()
class Accessrecord(models.Model):
    name=models.ForeignKey(Webpage,on_delete=models.CASCADE)
    author=models.CharField()
    date=models.DateField()
