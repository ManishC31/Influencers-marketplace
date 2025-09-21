from django.db import models

# Team Model: has data of the company employees
class Team(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    role = models.CharField(max_length=50)
    linkedin_link = models.CharField()
    instagram_link = models.CharField()
    facebook_link = models.CharField()
    photo = models.ImageField(upload_to="media/team/%Y/%m/%d/")
    # the photo will get uploaded to the folder media > team
    # %Y will create a folder with current year 2025
    # inside year folder, %m will create a folder of month 05 and folder of date will get created
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name