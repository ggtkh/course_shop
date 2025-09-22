from tastypie.resources import ModelResource
from shop.models import Category, Course
from tastypie.authorization import Authorization
from .authentication import CustomAuthentication


class CategoryResourse(ModelResource):
    class Meta:
        queryset = Category.objects.all()
        resourse_name = 'categories'
        allowed_methods = ['get']
        

class CourseResourse(ModelResource):
    class Meta:
        queryset = Course.objects.all()
        resourse_name = 'courses'
        allowed_methods = ['get', 'post', 'delete']
        excludes = ['reviews_qty', 'created_at']  # убирает выбранные поля(ключи) из объектов, передаваемых клиенту
        authentication = CustomAuthentication()
        authorization = Authorization()

    # Клиент -> сервер
    def hydrate(self, bundle):
        bundle.obj.category_id = bundle.data['category_id']
        return bundle
    
    # Сервер -> клиент
    # Отображение ключ = значение, при получении через GET
    def dehydrate(self, bundle):
        bundle.data['category'] = bundle.obj.category
        bundle.data['category_id'] = bundle.obj.category_id
        return bundle
    
    # Изменение отображения данных, при получении черуз GET
    def dehydrate_title(self, bundle):
        return bundle.data['title'].upper()
