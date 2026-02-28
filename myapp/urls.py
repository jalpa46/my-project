from django.urls import path
from .views import *

urlpatterns = [
    path('api/admin/',AdminAPI.as_view(),name='admin'),
    path('api/admin/<int:pk>/',AdminAPI.as_view(),name='admin'),

    path('api/admin/login/', AdminLoginAPI.as_view(), name='admin-login'),

    path('services/', ServicesAPI.as_view()),
    path('services/<int:pk>/', ServicesAPI.as_view()),

    path('portfolio/', PortfolioAPI.as_view()),
    path('portfolio/<int:pk>/', PortfolioAPI.as_view()),

    path('testimonial/', TestimonialAPI.as_view()),
    path('testimonial/<int:pk>/', TestimonialAPI.as_view()),

    path('clients/', ClientsAPI.as_view()),
    path('clients/<int:pk>/', ClientsAPI.as_view()),

    path('blogs/', BlogsAPI.as_view()),
    path('blogs/<int:pk>/', BlogsAPI.as_view()),

    path('contact/', ContactInquiriesAPI.as_view()),
    path('contact/<int:pk>/', ContactInquiriesAPI.as_view()),

    path('quotes/', QuoteRequestsAPI.as_view()),
    path('quotes/<int:pk>/', QuoteRequestsAPI.as_view()),

    path('kyc/', KycAPIView.as_view(), name='kyc-list'),
    path('kyc/<int:pk>/', KycAPIView.as_view(), name='kyc-detail'),
    
    path('kyc/', KycAPIView.as_view(), name='kyc-list'),
    path('kyc/<int:pk>/', KycAPIView.as_view(), name='kyc-detail'),
    
    path('client/', ClientView.as_view()),

    path('client/<int:pk>/', ClientView.as_view()),

    path('internship/', InternshipAPIView.as_view()),
    path('internship/<int:pk>/', InternshipAPIView.as_view()),

    path('career/', CareerAPIView.as_view()),
    path('career/<int:pk>/', CareerAPIView.as_view()),

    path('home_sections/', HomeSectionsView.as_view()),
    path('home_sections/<int:pk>/', HomeSectionsView.as_view()),

    path('career_internship/', CareerInternshipAPIView.as_view()),
    path('career_internship/<int:pk>/', CareerInternshipAPIView.as_view()),
    path('career_internship/<slug:slug>/', CareerInternshipAPIView.as_view()),

    path('jobs/', JobPositionsAPIView.as_view()),

    path('jobs/', JobPositionsAPIView.as_view()),
    path('jobs/<int:pk>/', JobPositionsAPIView.as_view()),
    path('jobs/<str:value>/', JobPositionsAPIView.as_view()),

    path('meta_details/', MetaDetailsAPI.as_view(), name='meta_details_list'),
    path('meta_details/<int:pk>/', MetaDetailsAPI.as_view(), name='meta_details_detail'),

    

]