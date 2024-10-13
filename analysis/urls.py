from django.urls import path
from . import views
urlpatterns = [path("upload/",views.upload, name="upload"),
               path("generate/<str:filename>",views.generate,name="generate"),
               path("generate/json/<str:filename>",views.generate_api,name="generate_api")]