from django.urls import path
from . import views_auth_html
from . import views_dashboard
from . import views_parking_detail
from . import views_reservation
from . import views_profile
from . import views_admin
from . import views_parking_crud
from . import views_api
from . import views_history


urlpatterns = [

    path('login/', views_auth_html.login_page, name='login'),
    path('register/', views_auth_html.register_page, name='register'),
    path('logout/', views_auth_html.logout_user, name='logout'),

    path('dashboard/', views_dashboard.dashboard, name='dashboard'),

    path('parking/<int:parking_id>/', views_parking_detail.parking_detail, name='parking_detail'),

    path('parking/<int:parking_id>/reserve/', views_reservation.reserve_place, name='reserve_place'),

    path('profile/', views_profile.user_profile, name='user_profile'),
    path('reservation/<int:reservation_id>/cancel/',views_admin.admin_cancel_reservation, name='admin_cancel_reservation'),

    path('admin-panel/', views_admin.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/user/<int:user_id>/delete/', views_admin.delete_user, name='delete_user'),
    path('admin-panel/user/<int:user_id>/toggle/', views_admin.toggle_user_active, name='toggle_user_active'),

     path("parking/<int:parking_id>/reserve/", views_reservation.reserve_place, name="reserve_place"),

    path('parking/add/', views_parking_crud.add_parking, name='add_parking'),
    path('parking/<int:parking_id>/edit/', views_parking_crud.edit_parking, name='edit_parking'),
    path('parking/<int:parking_id>/delete/', views_parking_crud.delete_parking, name='delete_parking'),

    path('api/verify_code/', views_api.verify_code, name='verify_code'),
    path('api/update_places/', views_api.update_places, name='update_places'),
    path("api/parking/<int:parking_id>/status/", views_api.get_parking_status, name="parking_status"),

    path("parking/<int:parking_id>/history/", views_history.parking_history, name="parking_history"),
    path("parking/<int:parking_id>/history/export_csv/", views_history.export_history_csv, name="export_history_csv"),
]
