from django.shortcuts import render, get_object_or_404
# from django.http import JsonResponse
from student.models import students
from .serializers import studentserializer,employeeserializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from employee.models import emplyee
from rest_framework.views import APIView
from django.http import Http404
from rest_framework import mixins,generics, viewsets
from blog.models import comments,blog
from blog.serializers import blogserializer, commentsserializer
# Create your views here.
# def api(request):
#     stu=students.objects.all()
#     lis=list(stu.values())
#     return JsonResponse(lis,safe=False)
@api_view(['GET','POST'])
def api(request):
    if request.method=='GET':
        stud=students.objects.all()
        serializer=studentserializer(stud, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method=="POST":
        serializer=studentserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET","PUT","DELETE","PATCH"])
def singlestudent(request, id):
    try:
        stud=students.objects.get(id=id)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method=="GET":
        serializer=studentserializer(stud)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method=="PUT":
        serializer=studentserializer(stud,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    elif request.method=="PATCH":
        serializer=studentserializer(stud,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    elif request.method=="DELETE":
        stud.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
# class classview(APIView):
#     def get(self, request):
#         emp=emplyee.objects.all()
#         serializer=employeeserializer(emp, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     def post(self, request):
#         serializer=employeeserializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
# class employee_details(APIView):
#     def empoyecheck(self,id):
#         try:
#             return emplyee.objects.get(id=id)
#         except:
#             raise Http404
#     def get(self, request,id):
#         emp=self.empoyecheck(id)
#         print(emp)
#         serializer=employeeserializer(emp)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     def put(self, request,id):
#         pk=self.empoyecheck(id)
#         print(pk)
#         serializer=employeeserializer(pk,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#     def delete(self,request,id):
#         employee = emplyee.objects.get(id=id)
#         employee.delete()
#         return Response(
#             {"message": "Deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )

# class classview(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset=emplyee.objects.all()
#     serializer_class=employeeserializer
#     def get(self,request):
#         return self.list(request)
#     def post(self,request):
#         return self.create(request)
    
# class employee_details(mixins.UpdateModelMixin, mixins.RetrieveModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset=emplyee.objects.all()
#     serializer_class=employeeserializer
#     def get(self,request, pk):
#         return self.retrieve(request,pk)
#     def put(self,request, pk):
#         return self.update(request,pk)
#     def delete(self,request, pk):
#         return self.destroy(request,pk)

# class classview(generics.ListAPIView,generics.CreateAPIView):
#     queryset=emplyee.objects.all()
#     serializer_class=employeeserializer

# class employee_details(generics.RetrieveUpdateDestroyAPIView):
#     queryset=emplyee.objects.all()
#     serializer_class=employeeserializer
#     lookup_field="pk"

# class employe(viewsets.ViewSet):
#     def list(self,request):
#         stu=emplyee.objects.all()
#         serializer=employeeserializer(stu, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     def create(self,request):
#         serializer=employeeserializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#     def retrieve(self,request,pk=None):
#         employe= get_object_or_404(emplyee, pk=pk)
#         serializer= employeeserializer(employe)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     def update(self,request,pk=None):
#         employe= get_object_or_404(emplyee, pk=pk)
#         serializer= employeeserializer(employe,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         return Response(status=status.HTTP_400_BAD_REQUEST)
#     def delete(self,request,pk=None):
#         employe= get_object_or_404(emplyee, pk=pk)
#         employe.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# class employe(viewsets.ModelViewSet):
#     queryset=emplyee.objects.all()
#     serializer_class=employeeserializer

class comment(generics.ListCreateAPIView):
    queryset=comments.objects.all()
    serializer_class=commentsserializer

class blogs(generics.ListCreateAPIView):
    queryset=blog.objects.all()
    serializer_class=blogserializer
class comment_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset=comments.objects.all()
    serializer_class=commentsserializer
    lookup_field='pk'
class blog_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset=blog.objects.all()
    serializer_class=blogserializer
    lookup_field='pk'