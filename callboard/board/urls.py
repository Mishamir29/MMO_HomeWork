# urls.py (приложения)
from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostListView.as_view(), name='post_list'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('post/new/', views.PostCreateView.as_view(), name='post_create'),
    path('post/<int:pk>/edit/', views.PostUpdateView.as_view(), name='post_edit'),
    path('post/<int:pk>/delete/', views.PostDeleteView.as_view(), name='post_delete'),
    path('post/<int:post_id>/respond/', views.ResponseCreateView.as_view(), name='add_response'),
    path('my-responses/', views.MyResponsesView.as_view(), name='my_responses'),
    path('response/<int:response_id>/accept/', views.accept_response, name='accept_response'),
    path('response/<int:response_id>/delete/', views.delete_response, name='delete_response'),
    path('signup/', views.signup, name='signup'),
    path('confirm/', views.confirm_email, name='confirm_email'),
]