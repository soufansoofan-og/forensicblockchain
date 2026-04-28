"""
URL configuration for Blockchain project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include

from myapp import views

urlpatterns = [
    path('index/',views.index),
    path('login/',views.logins),
    path('logins_post/',views.logins_post),
    path('Admin_home/', views.Admin_home),
    path('Police_add/', views.Police_add),
    path('Police_add_post/', views.Police_add_post),
    path('Police_edit/<id>', views.Police_edit),
    path('Police_edit_post/', views.Police_edit_post),
    path('Police_view/', views.Police_view),
    path('Delete_police/<id>', views.Delete_police),
    path('Hospital_add/', views.Hospital_add),
    path('Hospital_add_post/', views.Hospital_add_post),
    path('Hospital_edit/<id>', views.Hospital_edit),
    path('Hospital_edit_post/', views.Hospital_edit_post),
    path('Hospital_view/', views.Hospital_view),
    path('Delete_hospital/<id>', views.Delete_hospital),
    path('Lab_view/', views.Lab_view),
    path('Doctor_view/', views.Doctor_view),
    path('Final_report/', views.Final_report),
    path('Forensic_request_/', views.Forensic_request_),
    path('Assign_hospital/<id>', views.Assign_hospital),
    path('Assign_hospital_post/', views.Assign_hospital_post),

    path('Hospital_home/',views.Hospital_home),
    path('Doctor_add/',views.Doctor_add),
    path('Doctor_add_post/',views.Doctor_add_post),
    path('Doctor_edit/<id>',views.Doctor_edit),
    path('Doctor_edit_post/',views.Doctor_edit_post),
    path('Hospital_Doctors_view/',views.Hospital_Doctors_view),
    path('Delete_doctor/<id>',views.Delete_doctor),
    path('Lab_add/',views.Lab_add),
    path('Lab_add_post/',views.Lab_add_post),
    path('Lab_edit/<id>',views.Lab_edit),
    path('Lab_edit_post/<id>',views.Lab_edit_post),
    path('Labs_view/',views.Labs_view),
    path('Delete_lab/<id>',views.Delete_lab),
    path('view_assigned_lab/<id>',views.view_assigned_lab),
    path('Lab_report_view/<id>',views.Lab_report_view),
    path('Assign_lab/<id>',views. Assign_lab),
    path('Assign_lab_post/',views.Assign_lab_post),
    path('Forensic_report_assigned/',views.Forensic_report_assigned),
    path('Allocate_report/',views.Allocate_report),
    path('Assign_doctor/<id>',views.Assign_doctor),
    path('Assign_doctor_post/',views.Assign_doctor_post),

    path('Lab_home/',views.Lab_home),
    path('Verify_forensic_report_hospital/',views.Verify_forensic_report_hospital),
    path('Add_final_report/<id>',views.Add_final_report),
    path('Add_final_report_post/',views.Add_final_report_post),


    path('Doctor_home/',views.Doctor_home),
    path('Allocated_report/',views.Allocated_report),
    path('Verify_report_doctor/<id>',views.Verify_report_doctor,),


    path('Police_login/',views.Police_login),
    path('Police_add_case/',views.Police_add_case),
    path('Police_view_case/',views.Police_view_case),
    path('Police_add_case_evidence/',views. Police_add_case_evidence),
    path('Police_view_case_dropdown/',views. Police_view_case_dropdown),
    path('Police_view_case_evidence/',views. Police_view_case_evidence),
    path('Police_view_lab/',views.Police_view_lab),
    path('Police_send_requests/',views.Police_send_requests),
    path('Police_view_case_evidence_status/',views.Police_view_case_evidence_status),
    path('Police_view_lab_report/',views.Police_view_lab_report),
    path('Police_delete_case/',views.Police_delete_case),
    path('Police_close_case/',views.Police_close_case),




    path('Signouts/',views.logout_view),



]
