from django.urls import path
from . import views
urlpatterns = [
    path('todo/',views.TodoView.as_view(), name='todo-list'),
    #I HAVE TO USE INT HERE BCOS BY THE DEFAULT IT HAS TO BE THE PRIMARY KEY WHICH IS AN INTEGER    
    path('todo/<int:id>/',views.TodoDetailView.as_view(), name='todo-detail'),
]