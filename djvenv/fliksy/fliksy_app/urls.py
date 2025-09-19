from django.urls import path
from . import views

urlpatterns = [

path('',views.index,name='index'),
 path('register',views.registers,name='register'),
   path('login',views.login,name='login'),
   path('my_network',views.my_network,name='my_network'),
   path('my_profile',views.self_view_profile,name='view_profile'),
   path('user_profile_view<int:user_id>/',views.user_profile_view,name='user_profile_view'),
   path('edit_profile',views.edit_profile,name='edit_profile'),
   path('log_out',views.log_out,name='log_out'),
   path('send_follow<int:user_id>/',views.send_follows,name='send_follow'),
   path('follow_accept<int:follow_id>',views.accept,name='follow_accept'),
   path('follow_reject<int:follow_id>',views.reject,name='follow_reject'),
   path('view_followers',views.view_followers,name='view_followers'),
   path('view_following',views.view_following,name='view_following'),
   path('add_post',views.add_post,name='add_post'),
   path('reels',views.reels,name='reels'),
   path('likes<int:post_id>',views.likes,name='likes'),
   path('commentes<int:post_id>',views.comments,name='comments'),
   path('view_single_post<int:post_id>',views.get_single_post,name='get_single_post'),
   path('delete_post<int:post_id>',views.delete_posts,name='delete_post'),
   path('chat_view_users',views.chat_view_users,name='chat_view_users'),
   path('chat/<int:user_id>/',views.chats,name='chat'),
   path('user_single_post/<int:post_id>/',views.user_single_post,name='user_single_post'),
    path('view_user_followers<int:user_id>',views.users_followers,name='view_user_followers'),
   path('view_user_following<int:user_id>',views.users_following,name='view_user_following'),
   path('add_story',views.upload_story,name='add_Story'),
   path('view_story<int:user_id>',views.view_story,name='view_story'),
   path('index_story/<int:user_id>/<int:index>/',views.view_story,name='index_story'),

]
