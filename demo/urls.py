"""
URL configuration for demo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from streamlit import logout
from myapp import views
urlpatterns =[
    path('admin/', admin.site.urls),
    path('myhome/',views.home),
    path('about/',views.about),
    path('form/',views.form),
    path('formcode/',views.formcode),
    path('formshow/',views.formshow),
    path('formdelete/<int:id>',views.formdelete),
    path('formedit/<int:id>',views.formedit),
    path('formupdate/',views.formupdate),
    path('fileupload/',views.fileupload),
    path('fileuploadcode/',views.fileuploadcode),
    path('SignUp/',views.signup),
    path('signupcode/',views.signupcode),
    path('login/',views.login),
    path('logincode/',views.logincode),
    path('dashboard/',views.dashboard),
    path('profile/',views.profile),
    path('changepassword/', views.changepassword),
    path('changepasswordcode/',views.changepasswordcode),
    path('logout/',views.logout),
]

