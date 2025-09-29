from django.urls import path

from . import views
urlpatterns=[
    path('send/',views.send,name="send"),
    path("get/",views.get,name="get"),
]