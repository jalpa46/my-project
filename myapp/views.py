from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import *
from .models import *

# Create your views here.
class AdminAPI(APIView):
    def get(self, request, pk=None):

        # 🔹 Get single admin
        if pk:
            try:
                admin = Admin.objects.get(pk=pk)
            except Admin.DoesNotExist:
                return Response(
                    {"message": "Admin not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = AdminSerializer(admin)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # 🔹 Get all admins
        admins = Admin.objects.all()
        serializer = AdminSerializer(admins, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        serializer = AdminSerializer(data=request.data)
       
        if serializer.is_valid():
            admin = serializer.save()
           
            return Response({
                "message": "Admin registered successfully",
                "admin": AdminSerializer(admin).data
            }, status=status.HTTP_201_CREATED)
       
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class AdminLoginAPI(APIView):
    """Login admin and return JWT tokens"""
    def post(self, request):
        serializer = AdminLoginSerializer(data=request.data)

        if serializer.is_valid():
            admin = serializer.validated_data['admin']

            return Response({
                "message": "Login successful",
                "admin": AdminSerializer(admin).data
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class ServicesAPI(APIView):

    # ✅ GET (All + Single)
    def get(self, request, pk=None):

        if pk:
            service = get_object_or_404(Services, pk=pk)
            serializer = ServicesSerializer(service)
        else:
            services = Services.objects.all().order_by("-id")
            serializer = ServicesSerializer(services, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    # ✅ POST
    def post(self, request):

        serializer = ServicesSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Service created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ PATCH
    def patch(self, request, pk=None):

        service = get_object_or_404(Services, pk=pk)
        serializer = ServicesSerializer(service, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Service updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ DELETE
    def delete(self, request, pk=None):

        service = get_object_or_404(Services, pk=pk)
        service.delete()

        return Response(
            {
                "status": "success",
                "message": "Service deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        
        )
class PortfolioAPI(APIView):

    # ✅ GET (All & Single)
    def get(self, request, pk=None):

        if pk:
            portfolio = get_object_or_404(Portfolio, pk=pk)
            serializer = PortfolioSerializer(portfolio)
        else:
            portfolios = Portfolio.objects.all().order_by("-id")
            serializer = PortfolioSerializer(portfolios, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    # ✅ POST (Create)
    def post(self, request):

        serializer = PortfolioSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Portfolio created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ PATCH (Partial Update)
    def patch(self, request, pk=None):

        portfolio = get_object_or_404(Portfolio, pk=pk)
        serializer = PortfolioSerializer(portfolio, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Portfolio updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ DELETE
    def delete(self, request, pk=None):

        portfolio = get_object_or_404(Portfolio, pk=pk)
        portfolio.delete()

        return Response(
            {
                "status": "success",
                "message": "Portfolio deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )
class TestimonialAPI(APIView):

    # ✅ GET (All & Single)
    def get(self, request, pk=None):

        if pk:
            testimonial = get_object_or_404(Testimonial, pk=pk)
            serializer = TestimonialSerializer(testimonial)
        else:
            testimonials = Testimonial.objects.all().order_by("-id")
            serializer = TestimonialSerializer(testimonials, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    # ✅ POST (Create)
    def post(self, request):

        serializer = TestimonialSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Testimonial created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ PATCH (Partial Update)
    def patch(self, request, pk=None):

        testimonial = get_object_or_404(Testimonial, pk=pk)
        serializer = TestimonialSerializer(testimonial, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Testimonial updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ DELETE
    def delete(self, request, pk=None):

        testimonial = get_object_or_404(Testimonial, pk=pk)
        testimonial.delete()

        return Response(
            {
                "status": "success",
                "message": "Testimonial deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )
class ClientsAPI(APIView):

    # ✅ GET (All & Single)
    def get(self, request, pk=None):

        if pk:
            client = get_object_or_404(Clients, pk=pk)
            serializer = ClientsSerializer(client)
        else:
            clients = Clients.objects.all().order_by("-id")
            serializer = ClientsSerializer(clients, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    # ✅ POST (Create)
    def post(self, request):

        serializer = ClientsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Client created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ PATCH (Partial Update)
    def patch(self, request, pk=None):

        client = get_object_or_404(Clients, pk=pk)
        serializer = ClientsSerializer(client, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Client updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ DELETE
    def delete(self, request, pk=None):

        client = get_object_or_404(Clients, pk=pk)
        client.delete()

        return Response(
            {
                "status": "success",
                "message": "Client deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )
class BlogsAPI(APIView):

    # ✅ GET (All & Single)
    def get(self, request, pk=None):

        if pk:
            blog = get_object_or_404(Blogs, pk=pk)
            serializer = BlogsSerializer(blog)
        else:
            blogs = Blogs.objects.all().order_by("-id")
            serializer = BlogsSerializer(blogs, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


    # ✅ POST (Create)
    def post(self, request):

        serializer = BlogsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Blog created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ PATCH (Partial Update)
    def patch(self, request, pk=None):

        blog = get_object_or_404(Blogs, pk=pk)
        serializer = BlogsSerializer(blog, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Blog updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # ✅ DELETE
    def delete(self, request, pk=None):

        blog = get_object_or_404(Blogs, pk=pk)
        blog.delete()

        return Response(
            {
                "status": "success",
                "message": "Blog deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )
class ContactInquiriesAPI(APIView):

    # ✅ GET (All + Single)
    def get(self, request, pk=None):

        if pk:
            inquiry = get_object_or_404(Contact_inquiries, pk=pk)
            serializer = ContactInquiriesSerializer(inquiry)
        else:
            inquiries = Contact_inquiries.objects.all().order_by("-id")
            serializer = ContactInquiriesSerializer(inquiries, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    # ✅ POST (Create)
    def post(self, request):

        serializer = ContactInquiriesSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Inquiry submitted successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ PATCH (Update)
    def patch(self, request, pk=None):

        inquiry = get_object_or_404(Contact_inquiries, pk=pk)
        serializer = ContactInquiriesSerializer(
            inquiry, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Inquiry updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ DELETE
    def delete(self, request, pk=None):

        inquiry = get_object_or_404(Contact_inquiries, pk=pk)
        inquiry.delete()

        return Response(
            {
                "status": "success",
                "message": "Inquiry deleted successfully"
            },
            status=status.HTTP_200_OK   # use 200 to show message
        )
class QuoteRequestsAPI(APIView):

    # ✅ GET (All + Single)
    def get(self, request, pk=None):

        if pk:
            quote = get_object_or_404(Quote_requests, pk=pk)
            serializer = QuoteRequestsSerializer(quote)
        else:
            quotes = Quote_requests.objects.all().order_by("-id")
            serializer = QuoteRequestsSerializer(quotes, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    # ✅ POST (Create)
    def post(self, request):

        serializer = QuoteRequestsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Quote request submitted successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ PATCH (Update)
    def patch(self, request, pk=None):

        quote = get_object_or_404(Quote_requests, pk=pk)
        serializer = QuoteRequestsSerializer(
            quote, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Quote request updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ DELETE
    def delete(self, request, pk=None):

        quote = get_object_or_404(Quote_requests, pk=pk)
        quote.delete()

        return Response(
            {
                "status": "success",
                "message": "Quote request deleted successfully"
            },
            status=status.HTTP_200_OK
        )
    
class ClientView(APIView):
    def get(self, request, pk=None):
        if pk:
            client = Client.objects.filter(pk=pk).first()
            if not client:
                return Response({"status": "error", "message": "Client not found"}, status=404)
            serializer = ClientSerializer_add(client)
            return Response({
                "status": "success",
                "data": serializer.data
            }, status=200)
        else:
            clients = Client.objects.all().order_by('-pk')
            serializer = ClientSerializer_add(clients, many=True)
            return Response({
                "status": "success",
                "data": serializer.data
            }, status=200)
    def post(self, request):
            serializer = ClientSerializer_add(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({"message": "success", "data": serializer.data}, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def patch(self, request, pk):
        client = Client.objects.filter(pk=pk).first()
        if not client:
            return Response({"error": "Client not found"}, status=404)
        serializer = ClientSerializer_add(client, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Client updated", "data": serializer.data})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE method
    def delete(self, request, pk):
        client = Client.objects.filter(pk=pk).first()
        if not client:
            return Response({"error": "Client not found"}, status=404)
        client.delete()
        return Response({"message": "Client deleted"}, status=status.HTTP_204_NO_CONTENT)
    
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

    
class KycAPIView(APIView):
    parser_classes = [JSONParser, MultiPartParser, FormParser]

    def get(self, request, pk=None):
        client_id = request.query_params.get('client_id')

        if pk:
            kyc = get_object_or_404(Kyc, pk=pk)
            serializer = KycSerializer(kyc)
            return Response({"status": "success", "data": serializer.data})

        if client_id:
            kycs = Kyc.objects.filter(client_id=client_id).order_by('-pk')
        else:
            kycs = Kyc.objects.none()

        serializer = KycSerializer(kycs, many=True)
        return Response({"status": "success", "data": serializer.data})

    def post(self, request):
        serializer = KycSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            kyc = serializer.save()
            return Response({"status": "success", "data": KycSerializer(kyc).data},
                          status=status.HTTP_201_CREATED)
        return Response({"status": "error", "errors": serializer.errors},
                      status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk=None):
        if not pk:
            return Response({"status": "error", "message": "KYC ID required"},
                          status=status.HTTP_400_BAD_REQUEST)

        kyc = get_object_or_404(Kyc, pk=pk)
        serializer = KycSerializer(kyc, data=request.data, partial=True, context={'request': request})

        if serializer.is_valid():
            serializer.save()
            return Response({"status": "success", "data": serializer.data})

        return Response({"status": "error", "errors": serializer.errors},
                      status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None):
        if not pk:
            return Response({"status": "error", "message": "KYC ID required"},
                          status=status.HTTP_400_BAD_REQUEST)

        kyc = get_object_or_404(Kyc, pk=pk)

        partner_index = request.query_params.get('partner_index')
        if partner_index is not None:
            try:
                partner_index = int(partner_index)
                partners = kyc.partners.copy() if kyc.partners else []

                if partner_index < 0 or partner_index >= len(partners):
                    return Response({"status": "error", "message": "Invalid partner index"},
                                  status=status.HTTP_400_BAD_REQUEST)

                # Delete associated file if exists
                partner = partners[partner_index]
                if partner and 'document' in partner:
                    try:
                        file_path = partner['document'].lstrip('/')
                        if default_storage.exists(file_path):
                            default_storage.delete(file_path)
                    except Exception:
                        pass

                partners.pop(partner_index)
                kyc.partners = partners
                kyc.save()
                return Response({"status": "success", "message": "Partner deleted"})

            except (IndexError, ValueError):
                return Response({"status": "error", "message": "Invalid partner index"},
                              status=status.HTTP_400_BAD_REQUEST)

        kyc.delete()
        return Response({"status": "success", "message": "KYC deleted"},
                      status=status.HTTP_204_NO_CONTENT)
    
class InternshipAPIView(APIView):

    # ✅ GET (Single + All)
    def get(self, request, pk=None):

        if pk:
            internship = get_object_or_404(Internship, pk=pk)
            serializer = InternshipSerializer(internship)
        else:
            internships = Internship.objects.all().order_by("-id")
            serializer = InternshipSerializer(internships, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    # ✅ POST (Create)
    def post(self, request):

        serializer = InternshipSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Internship created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ PATCH (Partial Update)
    def patch(self, request, pk=None):

        internship = get_object_or_404(Internship, pk=pk)
        serializer = InternshipSerializer(
            internship,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Internship updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ DELETE
    def delete(self, request, pk=None):

        internship = get_object_or_404(Internship, pk=pk)
        internship.delete()

        return Response(
            {
                "status": "success",
                "message": "Internship deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )
    
class CareerAPIView(APIView):

    # ✅ GET (All + Single)
    def get(self, request, pk=None):

        if pk:
            career = get_object_or_404(Career, pk=pk)
            serializer = CareerSerializer(career)
        else:
            careers = Career.objects.all().order_by("-id")
            serializer = CareerSerializer(careers, many=True)

        return Response(
            {
                "status": "success",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    # ✅ POST (Create)
    def post(self, request):

        serializer = CareerSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Career created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ PATCH (Update)
    def patch(self, request, pk=None):

        career = get_object_or_404(Career, pk=pk)
        serializer = CareerSerializer(
            career,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": "success",
                    "message": "Career updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # ✅ DELETE
    def delete(self, request, pk=None):

        career = get_object_or_404(Career, pk=pk)
        career.delete()

        return Response(
            {
                "status": "success",
                "message": "Career deleted successfully"
            },
            status=status.HTTP_200_OK
        )
    
class HomeSectionsView(APIView):

    # ✅ GET (All data OR Single data)
    def get(self, request, pk=None):
        if pk:
            section = get_object_or_404(Home_sections, pk=pk)
            serializer = HomeSectionsSerializer(section)
            return Response(serializer.data)
        else:
            sections = Home_sections.objects.all()
            serializer = HomeSectionsSerializer(sections, many=True)
            return Response(serializer.data)


    # ✅ POST (Create)
    def post(self, request):
        serializer = HomeSectionsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # ✅ PATCH (Update)
    def patch(self, request, pk):
        section = get_object_or_404(Home_sections, pk=pk)
        serializer = HomeSectionsSerializer(section, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # ✅ DELETE
    def delete(self, request, pk):
        section = get_object_or_404(Home_sections, pk=pk)
        section.delete()
        return Response({"message": "Deleted successfully"}, status=status.HTTP_200_OK)
    

class CareerInternshipAPIView(APIView):

    # 🔹 GET (All + Single)
    from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Career_Internship
from .serializers import CareerInternshipSerializer


class CareerInternshipAPIView(APIView):

    def get(self, request, pk=None, slug=None):

    # ✅ Get by ID
        if pk is not None:
            internship = get_object_or_404(Career_Internship, pk=pk)
            serializer = CareerInternshipSerializer(internship)
            return Response({
                "success": True,
                "message": "Internship fetched successfully",
                "data": serializer.data
            })

        # ✅ Get by Slug
        if slug is not None:
            internship = get_object_or_404(Career_Internship, slug=slug)
            serializer = CareerInternshipSerializer(internship)
            return Response({
                "success": True,
                "message": "Internship fetched successfully",
                "data": serializer.data
            })

        # ✅ Get All
        internships = Career_Internship.objects.all()
        serializer = CareerInternshipSerializer(internships, many=True)

        return Response({
            "success": True,
            "message": "Internship list fetched successfully",
            "data": serializer.data
        })


    # 🔹 POST (Create)
    def post(self, request):
        serializer = CareerInternshipSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Created Successfully", "data": serializer.data},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # 🔹 PATCH (Partial Update)
    def patch(self, request, pk=None, slug=None):

        internship = None

        # ✅ Update by ID
        if pk is not None:
            internship = get_object_or_404(Career_Internship, pk=pk)

        # ✅ Update by Slug
        elif slug is not None:
            internship = get_object_or_404(Career_Internship, slug=slug)

        else:
            return Response(
                {"message": "ID or Slug is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = CareerInternshipSerializer(
            internship,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "message": "Updated Successfully",
                "data": serializer.data
            })

        return Response({
            "success": False,
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


    # 🔹 DELETE
    def delete(self, request, pk):
        internship = get_object_or_404(Career_Internship, pk=pk)
        internship.delete()
        return Response(
            {"message": "Deleted Successfully"},
            status=status.HTTP_200_OK
        )
    
class JobPositionsAPIView(APIView):

    # 🔹 GET (All + Single + Filter)
    def get(self, request, pk=None, value=None):

        # ✅ 1️⃣ Get by ID
        if pk is not None:
            job = get_object_or_404(Job_Positions, pk=pk)
            serializer = JobPositionsSerializer(job)
            return Response({
                "success": True,
                "message": "Job fetched successfully",
                "data": serializer.data
            })

        # ✅ 2️⃣ If string value exists
        if value is not None:

            # 🔥 If value matches experience → filter
            if value.lower() in ['fresher', 'experience']:
                jobs = Job_Positions.objects.filter(experience__iexact=value)

                serializer = JobPositionsSerializer(jobs, many=True)

                return Response({
                    "success": True,
                    "message": "Jobs filtered by experience",
                    "data": serializer.data
                })

            # 🔥 Otherwise treat as slug → single object
            job = get_object_or_404(Job_Positions, slug=value)

            serializer = JobPositionsSerializer(job)

            return Response({
                "success": True,
                "message": "Job fetched by slug",
                "data": serializer.data
            })

        # ✅ 3️⃣ Get All Jobs
        jobs = Job_Positions.objects.all()
        serializer = JobPositionsSerializer(jobs, many=True)

        return Response({
            "success": True,
            "message": "Job list fetched successfully",
            "data": serializer.data
        })


    # 🔹 POST (Create Job)
    def post(self, request):
        serializer = JobPositionsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "message": "Job created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "success": False,
            "message": "Validation error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


    # 🔹 PATCH (Update Job)
    def patch(self, request, pk=None, value=None):

        job = None

        # ✅ Update by ID
        if pk is not None:
            job = get_object_or_404(Job_Positions, pk=pk)

        # ✅ Update by Slug (if string value)
        elif value is not None:

            # ❗ Prevent experience keywords from updating
            if value.lower() in ['fresher', 'experience']:
                return Response({
                    "success": False,
                    "message": "Cannot update using experience URL"
                }, status=status.HTTP_400_BAD_REQUEST)

            job = get_object_or_404(Job_Positions, slug=value)

        else:
            return Response({
                "success": False,
                "message": "ID or Slug is required"
            }, status=status.HTTP_400_BAD_REQUEST)

        serializer = JobPositionsSerializer(job, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "message": "Job updated successfully",
                "data": serializer.data
            })

        return Response({
            "success": False,
            "message": "Validation error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    # 🔹 DELETE
    def delete(self, request, pk=None):

        if not pk:
            return Response({
                "success": False,
                "message": "ID is required"
            }, status=status.HTTP_400_BAD_REQUEST)

        job = get_object_or_404(Job_Positions, pk=pk)
        job.delete()

        return Response({
            "success": True,
            "message": "Job deleted successfully"
        }, status=status.HTTP_200_OK)


    
class MetaDetailsAPI(APIView):

    # ✅ GET all or single item
    def get(self, request, pk=None):
        if pk:
            try:
                meta = MetaDetails.objects.get(id=pk)
            except MetaDetails.DoesNotExist:
                return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
            serializer = MetaDetailsSerializer(meta)
            return Response(serializer.data)

        metas = MetaDetails.objects.all()
        serializer = MetaDetailsSerializer(metas, many=True)
        return Response(serializer.data)

    # ✅ POST create new meta
    def post(self, request):
        serializer = MetaDetailsSerializer(data=request.data)
        if serializer.is_valid():
            meta = serializer.create(serializer.validated_data)
            return Response(MetaDetailsSerializer(meta).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ✅ PATCH update existing meta
    def patch(self, request, pk=None):
        if not pk:
            return Response({"error": "ID required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            meta = MetaDetails.objects.get(id=pk)
        except MetaDetails.DoesNotExist:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = MetaDetailsSerializer(meta, data=request.data, partial=True)
        if serializer.is_valid():
            meta = serializer.update(meta, serializer.validated_data)
            return Response(MetaDetailsSerializer(meta).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ✅ DELETE existing meta
    def delete(self, request, pk=None):
        if not pk:
            return Response({"error": "ID required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            meta = MetaDetails.objects.get(id=pk)
        except MetaDetails.DoesNotExist:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

        meta.delete()
        return Response(status=status.HTTP_200_OK)


