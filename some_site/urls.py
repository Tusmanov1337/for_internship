from django.contrib import admin
from django.urls import include, path
from django.shortcuts import HttpResponseRedirect

urlpatterns = [
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
    path('', include("polls.urls")),
]
