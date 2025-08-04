from django.urls import path
from . import views
from django.contrib.auth import views as auth_views 

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('home2/', views.home2, name='home2'),
    path('organizer', views.neworganizer, name="organizer"),
    path('update_organizer/<str:organizer_id>', views.update_organizer, name='update_organizer'),
    path('update_organizer/updatedata_organizer/<str:organizer_id>', views.updatedata_organizer, name='updatedata_organizer'),
    path('viewdelete_organizer/<str:organizer_id>',views.viewdelete_organizer, name='viewdelete_organizer'),
    path('viewdelete_organizer/deletedata_organizer/<str:organizer_id>', views.deletedata_organizer, name='deletedata_organizer'),
    path('room', views.newroom, name="room"),
    path('update_room/<str:room_id>', views.update_room, name='update_room'),
    path('update_room/updatedata_room/<str:room_id>', views.updatedata_room, name='updatedata_room'),
    path('viewdelete_room/<str:room_id>',views.viewdelete_room, name='viewdelete_room'),
    path('viewdelete_room/deletedata_room/<str:room_id>', views.deletedata_room, name='deletedata_room'),
    path('signup_participant/', views.signup_participant, name='signup_participant'),
    path('login_participant/', views.login_participant, name='login_participant'),
    path('login_organizer/', views.login_organizer, name='login_organizer'),
    path('iConference', views.iConference, name="iConference"),
    path('update_icon/<str:iConference_id>', views.update_icon, name='update_icon'),
    path('update_icon/updatedata_icon/<str:iConference_id>', views.updatedata_icon, name='updatedata_icon'),
    path('viewdelete_icon/<str:iConference_id>',views.viewdelete_icon, name='viewdelete_icon'),
    path('viewdelete_icon/deletedata_icon/<str:iConference_id>', views.deletedata_icon, name='deletedata_icon'),
    path("display_icon", views.display_icon, name="display_icon"),
    path('speaker', views.speaker, name="speaker"),
    path("booking", views.booking, name="booking"),
    path("display_room", views.display_room, name="display_room"),
    path("display_organizer", views.display_organizer, name="display_organizer"),
    path("display_speaker", views.display_speaker, name="display_speaker"),
    path("display_user", views.display_user, name="display_user"),
    path("display_booking", views.display_booking, name="display_booking"),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    
]
