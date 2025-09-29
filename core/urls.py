
from django.urls import path,include


urlpatterns = [
    #path('admin/', admin.site.urls),
    path("form/",include("form.urls")),
    path("blog/",include("blog.urls")),
]

