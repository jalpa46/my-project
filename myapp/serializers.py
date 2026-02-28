from rest_framework import serializers
from .models import *
from rest_framework import serializers
from .models import Admin
from django.contrib.auth.hashers import make_password, check_password

from rest_framework import serializers
from .models import Admin


class AdminSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100, required=True)
    email = serializers.EmailField(required=True)
    phone = serializers.IntegerField(required=True)
    password = serializers.CharField(max_length=100, required=True)
    status = serializers.ChoiceField(choices=['Active', 'Inactive'], required=False)

    created_at = serializers.DateField(read_only=True)
    updated_at = serializers.DateField(read_only=True)

    # ✅ Create
    def create(self, validated_data):
        return Admin.objects.create(**validated_data)

    # ✅ Update
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.email = validated_data.get('email', instance.email)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.password = validated_data.get('password', instance.password)
        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance

 
from rest_framework import serializers
from .models import Admin


class AdminLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            admin = Admin.objects.get(email=email)
        except Admin.DoesNotExist:
            raise serializers.ValidationError({
                "message": "Invalid email or password"
            })

        # ✅ Plain text comparison
        if password != admin.password:
            raise serializers.ValidationError({
                "message": "Invalid email or password"
            })

        data['admin'] = admin
        return data
    
from rest_framework import serializers
from .models import Services

class ServicesSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100, required=True)
    image = serializers.FileField(required=True)
    title = serializers.CharField(max_length=100, required=True)
    subject = serializers.CharField(max_length=100, allow_null=True, allow_blank=True, required=False)
    short_description = serializers.CharField(allow_null=True, allow_blank=True, required=False)

    # ✅ CHANGED HERE (Multiple descriptions)
    descriptions_data = serializers.JSONField(required=False)

    status = serializers.ChoiceField(choices=[('Active', 'Active'), ('Inactive', 'Inactive')])
    created_at = serializers.DateField(read_only=True)
    updated_at = serializers.DateField(read_only=True)

    # ✅ CREATE
    def create(self, validated_data):
        return Services.objects.create(**validated_data)

    # ✅ UPDATE
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.image = validated_data.get('image', instance.image)
        instance.title = validated_data.get('title', instance.title)
        instance.subject = validated_data.get('subject', instance.subject)
        instance.short_description = validated_data.get('short_description', instance.short_description)

        # ✅ Updated for JSONField
        instance.descriptions_data = validated_data.get('descriptions_data', instance.descriptions_data)

        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance

    
class PortfolioSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100, required=True)
    image = serializers.FileField(required=True)
    type = serializers.ChoiceField(
        required=True,
        choices=[
            ('App', 'App'),
            ('Website', 'Website'),
            ('Dashboard', 'Dashboard'),
        ]
    )
    technology = serializers.CharField(max_length=100, required=True)
    status = serializers.ChoiceField(
        choices=[
            ('Active', 'Active'),
            ('Inactive', 'Inactive')
        ]
    )
    created_at = serializers.DateField(read_only=True)

    # ✅ Create
    def create(self, validated_data):
        return Portfolio.objects.create(**validated_data)

    # ✅ Update
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.image = validated_data.get('image', instance.image)
        instance.type = validated_data.get('type', instance.type)
        instance.status = validated_data.get('status', instance.status)
        instance.technology = validated_data.get('technology', instance.technology)
        instance.save()
        return instance
    
class TestimonialSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100,required=True)
    image = serializers.FileField()
    rating = serializers.IntegerField(required=True)
    review = serializers.CharField(max_length=100, required=True)
    status = serializers.ChoiceField(choices=[('Active', 'Active'), ('Inactive', 'Inactive')])
    
    created_at = serializers.DateField(read_only=True)

    # ✅ Create
    def create(self, validated_data):
        return Testimonial.objects.create(**validated_data)

    # ✅ Update
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.image = validated_data.get('image', instance.image)
        instance.rating = validated_data.get('rating', instance.rating)
        instance.review = validated_data.get('review', instance.review)
        instance.status = validated_data.get('status', instance.status)

        instance.save()
        return instance
from rest_framework import serializers
from .models import Clients


class ClientsSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100, required=True)
    company_name = serializers.CharField(max_length=100, allow_null=True, allow_blank=True, required=False)
    company_link = serializers.CharField(max_length=100, allow_null=True, allow_blank=True, required=False)
    logo = serializers.FileField(required=True)
    status = serializers.ChoiceField(
        choices=[('Active', 'Active'),
                 ('Inactive', 'Inactive')]
    )
    created_at = serializers.DateField(read_only=True)

    # ✅ Create
    def create(self, validated_data):
        return Clients.objects.create(**validated_data)

    # ✅ Update
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.company_name = validated_data.get('company_name', instance.company_name)
        instance.company_link = validated_data.get('company_link', instance.company_link)
        instance.logo = validated_data.get('logo', instance.logo)
        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance
    

class BlogsSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)

    # ✅ Required fields
    title = serializers.CharField(max_length=100, required=True)
    content = serializers.CharField(
        required=True,
        style={'base_template': 'textarea.html'}   # shows textarea in browsable API
    )

    # ✅ Optional fields
    slug = serializers.CharField(max_length=100, allow_null=True, allow_blank=True, required=False)
    short_description = serializers.CharField(
        style={'base_template': 'textarea.html'}, allow_blank=True, required=False)
    featured_image = serializers.FileField()
    status = serializers.ChoiceField(
        choices=[('Drafts', 'Drafts'),
                 ('Published', 'Published'),
                 ('Scheduled', 'Scheduled')],
        default='Drafts'
    )
    publish_date = serializers.DateTimeField(required=False, allow_null=True)
    meta_title = serializers.CharField(max_length=300, allow_null=True, allow_blank=True, required=False)
    meta_descrtiption = serializers.CharField(
        style={'base_template': 'textarea.html'} ,allow_null=True, allow_blank=True, required=False)
    meta_keyword = serializers.CharField(max_length=300, allow_null=True, allow_blank=True, required=False)
    hashtag=serializers.CharField(max_length=300, required=True)
    created_at = serializers.DateField(read_only=True)
    updated_at = serializers.DateField(read_only=True)

    # ✅ Extra validation (optional but good)
    def validate(self, data):
        if not data.get("title"):
            raise serializers.ValidationError({"title": "Title is required"})
        if not data.get("content"):
            raise serializers.ValidationError({"content": "Content is required"})
        return data

    # ✅ Create
    def create(self, validated_data):
        return Blogs.objects.create(**validated_data)

    # ✅ Update
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.content = validated_data.get('content', instance.content)
        instance.slug = validated_data.get('slug', instance.slug)
        instance.short_description = validated_data.get('short_description', instance.short_description)
        instance.featured_image = validated_data.get('featured_image', instance.featured_image)
        instance.status = validated_data.get('status', instance.status)
        instance.publish_date = validated_data.get('publish_date', instance.publish_date)
        instance.meta_title = validated_data.get('meta_title', instance.meta_title)
        instance.meta_descrtiption = validated_data.get('meta_descrtiption', instance.meta_descrtiption)
        instance.meta_keyword = validated_data.get('meta_keyword', instance.meta_keyword)
        instance.hashtag = validated_data.get('hashtag',instance.hashtag)
        instance.save()
        return instance

    
class ContactInquiriesSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    full_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=10)
    company_name = serializers.CharField(max_length=100, required=False, allow_null=True)
    subject = serializers.CharField(max_length=100, required=False, allow_null=True)
    message = serializers.CharField(max_length=140)
    inquiry_type = serializers.ChoiceField(choices=[
        ("General", "General"),
        ("Support", "Support"),
        ("Sales", "Sales"),
        ("Other", "Other"),
    ])
    status = serializers.ChoiceField(choices=[
        ("New", "New"),
        ("In_progress", "In_progress"),
        ("Resolved", "Resolved"),
        ("Closed", "Closed"),
    ], read_only=False)
    created_at = serializers.DateField(read_only=True)
    updated_at = serializers.DateField(read_only=True)

    def create(self, validated_data):
        return Contact_inquiries.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
class QuoteRequestsSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    full_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=10)
    company_name = serializers.CharField(max_length=100, required=False, allow_null=True)
    website = serializers.CharField(max_length=100, required=False, allow_null=True)

    services_type = serializers.ChoiceField(
        choices=[
            ('Web Devlopment','Web Devlopment'),
            ('Mobile App Devlopment','Mobile App Devlopment'),
            ('Software&Enterprise','Software&Enterprise'),
            ('Design','Design'),
            ('Maintenance','Maintenance')
        ],
        required=False,
        allow_null=True
    )

    project_title = serializers.CharField(max_length=100, required=False, allow_null=True)
    project_description = serializers.CharField(max_length=255)
    budget_range = serializers.CharField(max_length=100, required=False, allow_null=True)
    expected_start_date = serializers.DateField(required=False, allow_null=True)
    project_duration = serializers.CharField(max_length=100, required=False, allow_null=True)
    file_attachment = serializers.FileField(required=False, allow_null=True)

    priority = serializers.ChoiceField(
        choices=[
            ('low','low'),
            ('medium','medium'),
            ('high','high')
        ],
        default='medium'
    )

    status = serializers.ChoiceField(
        choices=[
            ('new','new'),
            ('reviewing','reviewing'),
            ('proposal_sent','proposal_sent'),
            ('approved','approved'),
            ('rejected','rejected')
        ],
        read_only=False
    )

    created_at = serializers.DateField(read_only=True)

    # ✅ CREATE
    def create(self, validated_data):
        return Quote_requests.objects.create(**validated_data)

    # ✅ UPDATE
    def update(self, instance, validated_data):

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance
    
class ClientSerializer_add(serializers.ModelSerializer):

    class Meta:
        model = Client
        fields = '__all__'
class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ['id', 'name']

from django.core.files.storage import default_storage


class KycSerializer(serializers.ModelSerializer):
    client = ClientSerializer(read_only=True)  # shows id and name
    partners = serializers.JSONField(required=False, default=list, allow_null=True)

    class Meta:
        model = Kyc
        fields = ['id', 'client', 'partners']

    def create(self, validated_data):
        request = self.context.get("request")
        client_id = self.initial_data.get("client")  # client id from request
        client = Client.objects.get(pk=client_id)
        partners_list = validated_data.pop("partners", [])

        kyc_instance, created = Kyc.objects.get_or_create(client=client, defaults={'partners': []})
        updated_partners = list(kyc_instance.partners or [])

        if request and request.FILES:
            for i, partner_obj in enumerate(partners_list):
                file_key = f"partners_{i}_document"
                uploaded_file = request.FILES.get(file_key)
                file_url = None
                if uploaded_file:
                    file_path = default_storage.save(f"partners/{uploaded_file.name}", uploaded_file)
                    file_url = default_storage.url(file_path)

                if isinstance(partner_obj, dict):
                    partner_obj["document"] = file_url
                    updated_partners.append(partner_obj)
                else:
                    updated_partners.append({"name": str(partner_obj), "document": file_url})
        else:
            for partner_obj in partners_list:
                if isinstance(partner_obj, dict):
                    updated_partners.append(partner_obj)
                else:
                    updated_partners.append({"name": str(partner_obj), "document": None})

        kyc_instance.partners = updated_partners
        kyc_instance.save()
        return kyc_instance

    def update(self, instance, validated_data):
        request = self.context.get("request")
        partners_data = validated_data.pop("partners", None)
        instance.client = validated_data.get("client", instance.client)

        if partners_data is not None:
            # PATCH or update partners
            for partner_info in partners_data:
                index = partner_info.get("index")
                action = partner_info.get("action", "update")  # default is update
                if index is None or index >= len(instance.partners):
                    continue

                if action == "delete":
                    instance.partners.pop(index)
                else:  # update
                    partner = instance.partners[index]
                    if "name" in partner_info:
                        partner["name"] = partner_info["name"]
                    if request and request.FILES:
                        file_key = f"partners_{index}_document"
                        uploaded_file = request.FILES.get(file_key)
                        if uploaded_file:
                            file_path = default_storage.save(f"partners/{uploaded_file.name}", uploaded_file)
                            partner["document"] = default_storage.url(file_path)
                    instance.partners[index] = partner

        instance.save()
        return instance


class InternshipSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    full_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    contact = serializers.CharField(max_length=15)
    address = serializers.CharField()
    city = serializers.ChoiceField(choices=[
        ('Pune', 'pune'),
        ('Navi Mumbai', 'navi mumbai'),
        ('Ahmedabad', 'ahmedabad'),
    ])
    techonology = serializers.CharField(max_length=100)
    resume = serializers.FileField()

    def validate_email(self, value):

        # For Update case (exclude current instance)
        instance = getattr(self, 'instance', None)

        if instance:
            if Internship.objects.exclude(pk=instance.pk).filter(email=value).exists():
                raise serializers.ValidationError(
                    "This email id is already exists."
                )
        else:
            if Internship.objects.filter(email=value).exists():
                raise serializers.ValidationError(
                    "This email id is already exists."
                )

        return value

    # Create Method
    def create(self, validated_data):
        return Internship.objects.create(**validated_data)

    # Update Method
    def update(self, instance, validated_data):
        instance.full_name = validated_data.get('full_name', instance.full_name)
        instance.email = validated_data.get('email', instance.email)
        instance.contact = validated_data.get('contact', instance.contact)
        instance.address = validated_data.get('address', instance.address)
        instance.city = validated_data.get('city', instance.city)
        instance.techonology = validated_data.get('techonology', instance.techonology)
        instance.resume = validated_data.get('resume', instance.resume)
        instance.save()
        return instance
    
class CareerSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    full_name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    contact = serializers.CharField(max_length=15)
    address = serializers.CharField()
    city = serializers.ChoiceField(choices=[
        ('Pune', 'pune'),
        ('Navi Mumbai', 'navi mumbai'),
        ('Ahmedabad', 'ahmedabad'),
    ])
    techonology = serializers.CharField(max_length=100)
    resume = serializers.FileField()

    # ✅ Email Validation (Already Exists Check)
    def validate_email(self, value):

        instance = getattr(self, 'instance', None)

        # 🔹 For Update (PATCH)
        if instance:
            if Career.objects.exclude(pk=instance.pk).filter(email=value).exists():
                raise serializers.ValidationError(
                    "This email id already exists."
                )
        # 🔹 For Create (POST)
        else:
            if Career.objects.filter(email=value).exists():
                raise serializers.ValidationError(
                    "This email id already exists."
                )

        return value

    # ✅ Create Method
    def create(self, validated_data):
        return Career.objects.create(**validated_data)

    # ✅ Update Method
    def update(self, instance, validated_data):
        instance.full_name = validated_data.get('full_name', instance.full_name)
        instance.email = validated_data.get('email', instance.email)
        instance.contact = validated_data.get('contact', instance.contact)
        instance.address = validated_data.get('address', instance.address)
        instance.city = validated_data.get('city', instance.city)
        instance.techonology = validated_data.get('techonology', instance.techonology)
        instance.resume = validated_data.get('resume', instance.resume)
        instance.save()
        return instance
    


class HomeSectionsSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200, required=False, allow_null=True, allow_blank=True)
    descriptions = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    image = serializers.ImageField(required=False, allow_null=True)
    status = serializers.ChoiceField(
        choices=[('Active', 'active'), ('Inactive', 'inactive')],
        default='active'
    )

    def create(self, validated_data):
        return Home_sections.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.descriptions = validated_data.get('descriptions', instance.descriptions)
        instance.image = validated_data.get('image', instance.image)
        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance


class CareerInternshipSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200, allow_null=True, required=False)
    slug = serializers.CharField(max_length=200, allow_null=True, required=False)
    descriptions = serializers.CharField()
    experience = serializers.CharField(max_length=300)
    project = serializers.ChoiceField(
        choices=[('withproject', 'withproject'),
                 ('without-project', 'without-project')],
        required=False
    )
    location = serializers.ChoiceField(
        choices=[('Ahemdabad', 'ahemdabad'),
                 ('Pune', 'pune'),
                 ('Mumbai', 'mumbai')],
        required=False
    )
    status = serializers.ChoiceField(
        choices=[('active', 'active'),
                 ('closed', 'closed')],
        required=False
    )
    image = serializers.ImageField(required=True)
    created_at = serializers.TimeField(read_only=True)
    updated_at = serializers.TimeField(read_only=True)

    # 🔹 Create Method
    def create(self, validated_data):
        return Career_Internship.objects.create(**validated_data)

    # 🔹 Update Method
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.slug = validated_data.get('slug', instance.slug)
        instance.descriptions = validated_data.get('descriptions', instance.descriptions)
        instance.experience = validated_data.get('experience', instance.experience)
        instance.project = validated_data.get('project', instance.project)
        instance.location = validated_data.get('location', instance.location)
        instance.status = validated_data.get('status', instance.status)
        instance.image = validated_data.get('image',instance.image)
        instance.save()
        return instance
    
from rest_framework import serializers
from .models import Job_Positions

class JobPositionsSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)

    title = serializers.CharField(max_length=100, required=False, allow_null=True)
    slug = serializers.CharField(required=False, allow_null=True)
    description = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    department = serializers.CharField(required=False, allow_blank=True, allow_null=True)

    job_type = serializers.ChoiceField(
        choices=[
            ('full-time','full-time'),
            ('part-time','part-time'),
            ('contact','contact'),
            ('remote','remote'),
            ('hybrid','hybrid'),
            ('onsite','onsite')
        ],
        required=False
    )

    # ✅ ADDED EXPERIENCE FIELD
    experience = serializers.ChoiceField(
        choices=[
            ('fresher','fresher'),
            ('experience','experience')
        ],
        required=False,
        default='fresher'
    )

    experience_required = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    salary_range = serializers.CharField(required=False, allow_blank=True, allow_null=True)

    location = serializers.ChoiceField(
        choices=[
            ('Ahemdabad','ahemdabad'),
            ('Mumbai','mumbai'),
            ('Pune','pune')
        ],
        required=False
    )

    status = serializers.ChoiceField(
        choices=[
            ('active','active'),
            ('closed','closed')
        ],
        required=False
    )

    created_at = serializers.TimeField(read_only=True)
    updated_at = serializers.TimeField(read_only=True)

    # ✅ CREATE
    def create(self, validated_data):
        return Job_Positions.objects.create(**validated_data)

    # ✅ UPDATE
    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance
from rest_framework import serializers

from rest_framework import serializers
from .models import MetaDetails


class MetaDetailsSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    page = serializers.ChoiceField(
        choices=[
            ('home', 'home'),
            ('service', 'service'),
            ('internship', 'internship'),
            ('portfolio', 'portfolio'),
            ('career', 'career'),
            ('about', 'about'),
            ('blogs', 'blogs'),
            ('faq', 'faq'),
            
        ],default='home'
    )

    meta_title = serializers.CharField(max_length=255)
    meta_description = serializers.CharField()

    # ✅ Important Fix Here
    meta_keywords = serializers.CharField(
        required=False,
        allow_null=True
    )

    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    # ✅ Convert "" → None automatically
    def validate_meta_keywords(self, value):
        if value == "":
            return None
        return value

    # ✅ CREATE
    def create(self, validated_data):
        return MetaDetails.objects.create(**validated_data)

    # ✅ UPDATE
    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance











 
 
