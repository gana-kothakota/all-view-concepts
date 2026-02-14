from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

# router=DefaultRouter()
# router.register('employe',views.employe, basename="employe")

urlpatterns = [
    path("student/",views.api),
    path("single/<int:id>/",views.singlestudent),
    # path("",include(router.urls))
    # path("class/",views.classview.as_view()),
    # path("class/<int:pk>/",views.employee_details.as_view()),

    path("comment/",views.comment.as_view()),
    path("blog/", views.blogs.as_view()),
    path("blog/<int:pk>/",views.blog_detail.as_view()),
    path("comment/<int:pk>/",views.comment_detail.as_view()),
]