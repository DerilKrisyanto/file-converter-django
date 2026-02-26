from django.urls import path
from . import views

urlpatterns = [

    # File Converter
    path("", views.file_converter, name="file_converter"),
    path("cv/process/", views.converter_process),
    path("cv/file/<str:filename>/", views.converter_download),
    path("cv/cleanup/", views.converter_cleanup),

]
