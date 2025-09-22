from api.models import CourseResourse, CategoryResourse
from tastypie.api import Api
from django.urls import path, include


# делает возможной привязку двух путей к одному корню (api/)
api = Api(api_name='v1')
api.register(CourseResourse())
api.register(CategoryResourse())

# api/v1/courseresourse/        GET, POST
# api/v1/courseresourse/1/      GET, DELETE 
# api/v1/categoryresourse/      GET
# api/v1/categoryresourse/1/    GET

# For POST, DELETE add header
# Key: Authorization
# Value: ApiKey pavlo:25112008

urlpatterns = [
    path('', include(api.urls), name='index')
]
