from django.db import models

# Create your models here.
class Admin(models.Model):
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )
    name=models.CharField(max_length=100,blank=True,null=True)
    email=models.EmailField(unique=True)
    phone=models.IntegerField(blank=True,null=True)
    password=models.CharField(max_length=100,)
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Inactive')
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)

    def __str__(self):
        return self.name

from django.db import models

class Services(models.Model):
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )

    name = models.CharField(max_length=100)
    image = models.FileField(upload_to='services-image/')
    title = models.CharField(max_length=100)
    subject = models.CharField(max_length=100, blank=True, null=True)
    short_description = models.TextField(blank=True, null=True)

    # ✅ MULTIPLE DESCRIPTIONS USING JSONFIELD
    descriptions_data = models.JSONField(blank=True, null=True)

    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default='Inactive')
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return self.name

class Portfolio(models.Model):
    TYPE_CHOICE=(
        ('App','App'),
        ('Website','Website'),
        ('Dashboard','Dashboard'),

    )
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )
    name=models.CharField(max_length=100)
    image=models.FileField(upload_to='portfolio/')
    type=models.CharField(max_length=100,choices=TYPE_CHOICE,default='App')
    technology=models.CharField(max_length=100,default='Unknown')
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Inactive')
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
class Testimonial(models.Model):
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )
    name=models.CharField(max_length=100,blank=True,null=True)
    image=models.FileField(upload_to='testimonial/')
    rating=models.IntegerField(blank=True,null=True)
    review=models.CharField(max_length=100,null=True,blank=True)
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Inactive')

    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Clients(models.Model):
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )
    name=models.CharField(max_length=100,blank=True,null=True)
    company_name=models.CharField(max_length=100,blank=True,null=True)
    company_link=models.CharField(max_length=100,blank=True,null=True)
    logo=models.FileField()
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Inactive')
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Blogs(models.Model):
    STATUS_CHOICES=(
        ('Drafts','Drafts'),
        ('Published','Published'),
        ('Scheduled','Scheduled'),
    )
    title=models.CharField(max_length=100)
    slug=models.CharField(max_length=100,blank=True,null=True,unique=True)
    short_description=models.TextField(blank=True,null=True)
    content=models.TextField(blank=True,null=True)
    featured_image=models.FileField()
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='Drafts')
    publish_date=models.DateTimeField(blank=True,null=True)
    meta_title=models.CharField(max_length=300,blank=True,null=True)
    meta_descrtiption=models.TextField(max_length=200,blank=True,null=True)
    meta_keyword=models.CharField(max_length=300,blank=True,null=True)
    hashtag=models.CharField(max_length=100,blank=True,null=True)

    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)


    def __str__(self):
        return self.title
    
class Contact_inquiries(models.Model):
    INQUIRY_TYPE_CHOICE=(
        ("General","General"),
        ("Support","Support"),
        ("Sales","Sales"),
        ("Other","Other")
    )
    STATUS_CHOICE=(
        ("New","New"),
        ("In_progress","In_progress"),
        ("Resolved","Resolved"),
        ("Closed","Closed"),
    )
    full_name=models.CharField(max_length=100)
    email=models.EmailField(unique=False)
    phone=models.IntegerField()
    company_name=models.CharField(max_length=100,blank=True,null=True)
    subject=models.CharField(max_length=100,blank=True,null=True)
    message=models.CharField(max_length=140)
    inquiry_type=models.CharField(max_length=100,choices=INQUIRY_TYPE_CHOICE,default="General")
    status=models.CharField(max_length=100,choices=STATUS_CHOICE,default="New")
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)

    def __str__(self):
        return self.full_name
    
class Quote_requests(models.Model):
    SERVICE_TYPE_CHOICE=(
        ('Web Devlopment','Web Devlopment'),
        ('Mobile App Devlopment','Mobile App Devlopment'),
        ('Software&Enterprise','Software&Enterprise'),
        ('Design','Design'),
        ('Maintenance','Maintenance')
    )
    PRIORITY_CHOICE=(
        ('low','low'),
        ('medium','medium'),
        ('high','high')
    )

    STATUS_CHOICE=(
        ('new','new'),
        ('reviewing','reviewing'),
        ('proposal_sent','proposal_sent'),
        ('approved','approved'),
        ('rejected','rejected')
    )
    full_name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    phone=models.IntegerField()
    company_name=models.CharField(max_length=100,blank=True,null=True)
    website=models.CharField(max_length=100,blank=True,null=True)
    services_type=models.CharField(max_length=100,choices=SERVICE_TYPE_CHOICE,blank=True,null=True)
    project_title=models.CharField(max_length=500,blank=True,null=True)
    project_description=models.TextField(max_length=100)
    budget_range=models.CharField(max_length=100,blank=True,null=True)
    expected_start_date=models.DateField(blank=True,null=True)
    project_duration=models.CharField(max_length=100,blank=True,null=True)
    file_attachment=models.FileField(blank=True,null=True)

    priority=models.CharField(max_length=100,choices=PRIORITY_CHOICE,default='medium')
    status=models.CharField(max_length=100,choices=STATUS_CHOICE,default='new')
    created_at=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.full_name
    
class Client(models.Model):
    name=models.CharField(max_length=200)
    email = models.CharField(max_length=100,unique=True)
    password=models.CharField(max_length=150)
    mobile_No = models.BigIntegerField()

    def __str__(self):
        return self.name
    
from django.db.models import JSONField


class Kyc(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    partners = JSONField(default=list, blank=True ,null=True)

    def __str__(self):
        return (self.client)
    
class Internship(models.Model):
    CITY_CHOICE=(
        ('Pune','pune'),
        ('Navi Mumbai','navi mumbai'),
        ('Ahmedabad','ahmedabad'),
    )
    full_name = models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    contact=models.CharField(max_length=15)
    address=models.TextField()
    city=models.CharField(max_length=100,choices=CITY_CHOICE,default='Ahemabad')
    techonology=models.CharField(max_length=100)
    resume=models.FileField(upload_to='internship/')

    def __str__(self):
        return self.full_name
    
from django.db import models


class Career(models.Model):
    CITY_CHOICE = (
        ('Pune', 'pune'),
        ('Navi Mumbai', 'navi mumbai'),
        ('Ahmedabad', 'ahmedabad'),
    )

    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(
        max_length=100,
        choices=CITY_CHOICE,
        default='Ahmedabad'   # ✅ corrected spelling
    )
    techonology = models.CharField(max_length=100)
    resume = models.FileField(upload_to='career/')

    def __str__(self):
        return self.full_name

class Home_sections(models.Model):
    STATUS_CHOICE=(
        ('Active','active'),
        ('Inactive','inactive'),
    )
    title=models.CharField(max_length=200,blank=True,null=True)
    descriptions=models.TextField(blank=True,null=True)
    image=models.ImageField(upload_to='home_sections/',blank=True,null=True)
    status=models.CharField(max_length=200,choices=STATUS_CHOICE,default='active')

    def __str__(self):
        return self.title
    
class Career_Internship(models.Model):
    PROJECT_CHOICE=(
        ('withproject','withproject'),
        ('without-project','without-project')
    )
    LOCATION_CHOICE=(('Ahemdabad','ahemdabad'),
                     ('Pune','pune'),
                     ('Mumbai','mumbai'))
    STATUS_CHOICE=(('active','active'),('closed','closed'))
    title=models.CharField(max_length=200,blank=True,null=True)
    slug=models.CharField(max_length=200,blank=True,null=True,unique=True)
    descriptions=models.TextField()
    experience=models.CharField(max_length=300)
    project=models.CharField(max_length=100,choices=PROJECT_CHOICE,default='without-project',
                             blank=True,null=True)
    location=models.CharField(max_length=100,choices=LOCATION_CHOICE,default='ahemdabad',
                              blank=True,null=True)
    status=models.CharField(max_length=100,blank=True,null=True,
                            choices=STATUS_CHOICE,default='active')
    image=models.ImageField(upload_to='career_internship/')
    created_at=models.TimeField(auto_now_add=True)
    updated_at=models.TimeField(auto_now=True)

    def __str__(self):
        return self.title
    
class Job_Positions(models.Model):
    title=models.CharField(max_length=100,blank=True,null=True)
    slug=models.CharField(unique=True,blank=True,null=True)
    description=models.TextField(blank=True,null=True)
    department=models.CharField(max_length=200,blank=True,null=True)
    JOB_TYPE_CHOICE=(('full-time','full-time'),
                     ('part-time','part-time'),
                     ('contact','contact'),
                     ('remote','remote'),
                     ('hybrid','hybrid'),
                     ('onsite','onsite'))
    job_type=models.CharField(max_length=100,blank=True,null=True
                              ,choices=JOB_TYPE_CHOICE,default='full-time')
    EXPERIENCE_CHOICE=(('fresher','fresher'),
                       ('experience','experience'))
    experience=models.CharField(max_length=100,choices=EXPERIENCE_CHOICE,default="fresher")
    experience_required=models.CharField(max_length=100,blank=True,null=True)
    salary_range=models.CharField(max_length=100,blank=True,null=True)
    LOCATION_CHOICE=(('Ahemdabad','ahemdabad'),
                     ('Mumbai','mumbai'),
                     ('Pune','pune'),)
    location=models.CharField(max_length=100,blank=True,null=True,
                              choices=LOCATION_CHOICE,default='Ahemdabad')
    STATUS_CHOICE=(('active','active'),
                   ('closed','closed'))
    status=models.CharField(max_length=100,blank=True,null=True,
                            choices=STATUS_CHOICE,default='active')
    created_at=models.TimeField(auto_now_add=True)
    updated_at=models.TimeField(auto_now=True)

    def __str__(self):
        return self.title
    
from django.db import models

class MetaDetails(models.Model):
    PAGE_CHOICES = [
        ('home', 'Home'),
        ('service', 'Service'),
        ('internship', 'Internship'),
        ('portfolio', 'Portfolio'),
        ('career', 'Career'),
        ('about', 'About'),
        ('blogs', 'Blogs'),
        ('faq', 'FAQ'),
    ]

    page = models.CharField(max_length=50, choices=PAGE_CHOICES,default='home')
    meta_title = models.CharField(max_length=255)
    meta_description = models.TextField()
    meta_keywords = models.TextField(blank=True, null=True,default=None)
   

    def __str__(self):
        return f"{self.page} - {self.meta_title}"


    






    



    


    



    

    
