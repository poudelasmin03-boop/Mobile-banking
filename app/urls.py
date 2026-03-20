
from django.urls import path
from .views import home_views,login_views,register_views,logout_views,deposit_views,transcation,withdraw_viwes,clear_history
urlpatterns = [
   path('',home_views,name="home"),
   path('login',login_views,name="login"),
   path('register',register_views,name="register"),
   path('logout',logout_views,name="logout"),
   path('desposit',deposit_views,name="deposit"),
   path('transcation',transcation,name="transcation"),
   path('withdraw',withdraw_viwes,name="withdraw"),
   path('clear',clear_history,name="clear")
   
   
]
