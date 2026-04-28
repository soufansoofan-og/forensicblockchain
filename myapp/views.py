from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import Group
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.shortcuts import render, redirect

from django.contrib.auth.models import User

# Create your views here.
from myapp.blockchain import add_evidence_blockchain, generate_file_hash, evidence_contract
from myapp.models import *


def index(request):
    return render(request,'index.html')


def logins(request):
    return render(request, 'login.html')


def logins_post(request):
    username = request.POST['username']
    password = request.POST['password']
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request,user)
        if user.groups.filter(name="admin").exists():
            messages.success(request,'Welcome Admin....!!!')
            return redirect('/myapp/Admin_home/')
        elif user.groups.filter(name="hospital").exists():
            login(request, user)
            messages.success(request,'Welcome Hospital....!!!')
            return redirect('/myapp/Hospital_home/')
        elif user.groups.filter(name="lab").exists():
            login(request, user)
            messages.success(request,'Welcome Lab....!!!')
            return redirect('/myapp/Lab_home/')
        elif user.groups.filter(name="doctor").exists():
            login(request, user)
            messages.success(request,'Welcome Doctor....!!!')
            return redirect('/myapp/Doctor_home/')
        else:
            messages.error(request, 'Wrong username and password....!!!')
            return redirect('/myapp/login/')
    else:
        messages.error(request, 'Wrong username and password....!!!')
        return redirect('/myapp/login/')



@login_required(login_url='/myapp/login/')
def Admin_home(request):
    return render(request,'Admin/adminindex.html')

@login_required(login_url='/myapp/login/')
def Police_add(request):
    return render(request,'Admin/police_add.html')

def Police_add_post(request):
    fname = request.POST['firstname']
    mail = request.POST['emailid']
    phone = request.POST['phone']
    place = request.POST['place']
    district = request.POST['district']
    image = request.FILES['photo']
    fs = FileSystemStorage()
    filename=fs.save(image.name,image)

    if User.objects.filter(username=mail).exists():
        messages.error(request,'Username already exists')
        return redirect('/myapp/Police_add/')

    #Create Django user
    user = User.objects.create(username=mail,password=make_password(phone))
    user.groups.add(Group.objects.get(name='police'))

    i = Police()
    i.name = fname
    i.email = mail
    i.phone = phone
    i.place = place
    i.district = district
    i.photo = filename
    i.LOGIN_id = user.id
    i.save()
    messages.success(request, 'Added Successfully')
    return redirect('/myapp/Police_add/')


@login_required(login_url='/myapp/login/')
def Police_edit(request,id):
    data=Police.objects.get(id=id)
    return render(request,'Admin/police_edit.html',{'data':data})


def Police_edit_post(request):
    id = request.POST['id']
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    place = request.POST['place']
    district = request.POST['district']
    i= Police.objects.get(id=id)

    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        filename = fs.save(photo.name, photo)
        i.photo = filename
        i.save()

    i.name = name
    i.email = email
    i.phone = phone
    i.place = place
    i.district = district

    user=User.objects.get(id=i.LOGIN.id)
    user.username=email
    user.password=make_password(phone)
    user.save()
    i.save()



    messages.success(request,"Police details updated successfully")
    return redirect('/myapp/Police_view/')


@login_required(login_url='/myapp/login/')
def Police_view(request):
    a = Police.objects.all()
    return render(request,'Admin/police_view.html',{"data":a})


def Delete_police(request,id):
    obj=Police.objects.get(id=id)
    obj.delete()
    user=User.objects.get(id=obj.LOGIN.id)
    user.delete()
    return redirect('/myapp/Police_view/')


@login_required(login_url='/myapp/logins/')
def Hospital_add(request):
    return render(request,'Admin/hospital_add.html')

def Hospital_add_post(request):
    fname = request.POST['name']
    mail = request.POST['email']
    phone = request.POST['phone']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']
    licenseno = request.POST['licenseno']

    #Prevent duplicate user
    if User.objects.filter(username=mail).exists():
        return redirect('/myapp/Hospital_add/')
    #Create Django user
    user = User.objects.create(username=mail, password=make_password(phone))
    user.groups.add(Group.objects.get(name='Hospital'))

    i= Hospital()
    i.name = fname
    i.email = mail
    i.phone = phone
    i.place = place
    i.post = post
    i.district = district
    i.licenseno = licenseno
    i.LOGIN_id = user.id
    i.save()
    messages.success(request,"Hospital details added successfully")
    return redirect('/myapp/Hospital_add/')


@login_required(login_url='/myapp/login/')
def Hospital_edit(request,id):
    data=Hospital.objects.get(id=id)
    return render(request,'Admin/hospital_edit.html',{'data':data})


def Hospital_edit_post(request):
    id = request.POST['id']
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']
    licenseno = request.POST['licenseno']

    i= Hospital.objects.get(id=id)
    i.name = name
    i.email = email
    i.phone = phone
    i.place = place
    i.post = post
    i. district = district
    i.licenseno = licenseno
    user=User.objects.get(id=i.LOGIN.id)
    user.username=email
    user.password=make_password(phone)
    user.save()
    i.save()

    messages.success(request,"Hospital details updated successfully")
    return redirect('/myapp/Hospital_view')


@login_required(login_url='/myapp/login/')
def Hospital_view(request):
    a = Hospital.objects.all()
    return render(request,'Admin/hospital_view.html',{"data":a})


def Delete_hospital(request,id):
    obj=Hospital.objects.get(id=id)
    obj.delete()
    user=User.objects.get(id=obj.LOGIN.id)
    user.delete()
    return redirect('/myapp/Hospital_view/')


@login_required(login_url='/myapp/login/')
def Lab_view(request):
    a = Lab.objects.all()
    return render(request,'Admin/lab_view.html',{"data":a})


@login_required(login_url='/myapp/login/')
def Doctor_view(request):
    a = Doctor.objects.all()
    return render(request,'Admin/doctor_view.html', {"data": a})


@login_required(login_url='/myapp/login/')
def Final_report(request):
    a = Report.objects.all()
    return render(request,'Admin/report_final.html',{"data":a})


@login_required(login_url='/myapp/login/')
def Forensic_request_(request):
    a = Forensicrequest.objects.all()
    return render(request,'Admin/forensic_request_assign_hospital.html',{"data":a})


@login_required(login_url='/myapp/login/')
def Assign_hospital(request,id):
    r=Forensicrequest.objects.get(id=id)
    a = Hospital.objects.all()
    return render(request,'Admin/assign_hospital.html',{'data':a,'request':r})


def Assign_hospital_post(request):
    h=request.POST['hospital']
    r=request.POST['request']
    hh=Hospital.objects.get(id=h)
    rr=Forensicrequest.objects.get(id=r)
    rr.status = "assigned"
    rr.save()

    obj=Assign_Hospital_to_Forensicrequest()
    obj.REQUEST=rr
    obj.HOSPITAL=hh
    obj.date =datetime.now()
    obj.status ="assigned"
    obj.save()
    return redirect('/myapp/Forensic_request_/')



@login_required(login_url='/myapp/login/')
def Hospital_home(request):
    return render(request,'Hospital/index.html')


@login_required(login_url='/myapp/login/')
def Doctor_add(request):
    return render(request,'Hospital/doctor_add.html')

@login_required(login_url='/myapp/login/')
def Doctor_add_post(request):
    fname = request.POST['firstname']
    mail = request.POST['emailid']
    phone = request.POST['phone']
    image = request.FILES['image']
    specialization = request.POST['specialization']
    department = request.POST['department']
    qualification = request.POST['qualification']
    gender = request.POST['gender']
    dob = request.POST['dob']
    password = request.POST['password']
    fs = FileSystemStorage()
    filename = fs.save(image.name,image)
    r=request.user
    f=Hospital.objects.get(LOGIN=r )
    #prevent duplicate user
    if User.objects.filter(username=mail).exists():
        messages.error(request, 'Username already exists')
        return redirect('/myapp/Doctor_add/')
    #Create Django user
    user = User.objects.create(username=mail,password=make_password(password))
    user.groups.add(Group.objects.get(name='doctor'))

    i = Doctor()
    i.name = fname
    i.email = mail
    i.phone = phone
    i.image = filename
    i.specialization = specialization
    i.department = department
    i.qualification = qualification
    i.gender = gender
    i.dob = dob
    i.HOSPITAL_id = f.id
    i.LOGIN_id = user.id
    i.save()
    messages.success(request, 'Added Successfully')
    return redirect('/myapp/Hospital_Doctors_view')


@login_required(login_url='/myapp/login/')
def Doctor_edit(request,id):
    data=Doctor.objects.get(id=id)
    return render(request,'Hospital/doctor_edit.html',{'data':data})


def Doctor_edit_post(request):
    id = request.POST['id']
    name = request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    specialization = request.POST['specialization']
    department = request.POST['department']
    qualification = request.POST['qualification']
    gender = request.POST['gender']
    dob = request.POST['dob']

    i= Doctor.objects.get(id=id)
    if 'image' in request.FILES:
        photo = request.FILES['image']
        fs = FileSystemStorage()
        filename = fs.save(photo.name, photo)
        i.image = filename
        i.save()

    i.name = name
    i.email = email
    i.phone =phone
    i.specialization = specialization
    i.department = department
    i.qualification = qualification
    i.gender = gender
    i.dob = dob
    user=User.objects.get(id=i.LOGIN.id)
    user.username=email
    user.password=make_password(phone)
    user.save()
    i.save()

    messages.success(request, "Doctor details updated successfully")
    return redirect('/myapp/Hospital_Doctors_view/')


@login_required(login_url='/myapp/login/')
def Hospital_Doctors_view(request):
    a = Doctor.objects.filter(HOSPITAL__LOGIN_id=request.user)
    return render(request,'Hospital/doctor_view.html',{"data":a})


def Delete_doctor(request,id):
    obj=Doctor.objects.get(id=id)
    obj.delete()
    user=User.objects.get(id=obj.LOGIN.id)
    user.delete()
    return  redirect('/myapp/Hospital_Doctors_view/')


@login_required(login_url='/myapp/login/')
def Assign_doctor(request,id):
    rid=id
    hid = request.user
    h = Hospital.objects.get(LOGIN=hid)
    l = Doctor.objects.filter(HOSPITAL=h)
    return render(request, 'Hospital/assign_doctor.html', {'data': l,'report_id':rid})



def Assign_doctor_post(request):
    l=request.POST['doctor']
    r=request.POST['report']
    hid=Hospital.objects.get(LOGIN=request.user)
    report = Report.objects.get(id=r)
    obj=Allocatedreport()
    obj.HOSPITAL=hid
    obj.DOCTOR_id=l
    obj.REPORT_id=r
    obj.date =datetime.now()
    obj.status ="assigned to doctor"
    obj.save()
    report.status='assigned to doctor'
    report.save()
    return redirect('/myapp/Forensic_report_assigned/')



@login_required(login_url='/myapp/login/')
def Lab_add(request):
    return render(request,'Hospital/lab_add.html')



@login_required(login_url='/myapp/login/')
def Lab_add_post(request):
    fname = request.POST['firstname']
    licenseno = request.POST['licenseno']
    mail = request.POST['emailid']
    phone = request.POST['phone']
    pin = request.POST['pincode']
    password = request.POST['password']

    #prevent duplicate user
    if User.objects.filter(username=mail).exists():
        messages.error(request, 'Username already exists')
        return redirect('/myapp/Lab_add/')
    #Create Django user
    user = User.objects.create(username=mail,password=make_password(password))
    user.groups.add(Group.objects.get(name='lab'))

    i=Lab()
    i.name = fname
    i.licenseno = licenseno
    i.email = mail
    i.phone = phone
    i.pin = pin
    i.HOSPITAL = Hospital.objects.get(LOGIN=request.user)
    i.LOGIN = user
    i.save()
    messages.success(request,'Added Successfully')
    return redirect('/myapp/Labs_view/')


@login_required(login_url='/myapp/login/')
def Lab_edit(request,id):
    data=Lab.objects.get(id=id)
    return render(request,'Hospital/lab_edit.html',{'data':data})

#
# def Lab_edit_post(request,id):
#     print('uuuuuuuuuuuuuuuuuuuuu')
#     a=Lab.objects.get(id=id)
#     a.name = request.POST['name']
#     a.licenseno = request.POST['licenseno']
#     a.email = request.POST['email']
#     a.phone = request.POST['phone']
#     a.pin = request.POST['pincode']
#     user=User.objects.get(id=a.LOGIN.id)
#     user.username=a.email
#     user.username=make_password(a.phone)
#     user.save()
#     a.save()
#
#
#     messages.success(request,"Lab details updated successfully")
#     return redirect('/myapp/Labs_view/')





def Lab_edit_post(request, id):
    a = Lab.objects.get(id=id)

    a.name = request.POST['name']
    a.licenseno = request.POST['licenseno']
    a.email = request.POST['email']
    a.phone = request.POST['phone']
    a.pin = request.POST['pincode']

    user = User.objects.get(id=a.LOGIN.id)
    user.username = a.email
    user.set_password(a.phone)
    user.save()

    a.save()

    messages.success(request, "Lab details updated successfully")
    return redirect('/myapp/Labs_view/')



@login_required(login_url='/myapp/login/')
def Labs_view(request):
    a = Lab.objects.filter(HOSPITAL__LOGIN_id=request.user )
    return render(request,'Hospital/lab_view.html',{"data":a})


def Delete_lab(request,id):
    obj=Lab.objects.get(id=id)
    obj.delete()
    user=User.objects.get(id=obj.LOGIN.id)
    user.delete()
    return redirect('/myapp/Labs_view/')


@login_required(login_url='/myapp/login/')
def view_assigned_lab(request,id):
    x = Assign_Hospital_to_Forensicrequest.objects.get(id=id)
    b = Hospital_Assign_Lab.objects.get(ASSIGN=x)
    a = Lab.objects.filter(id=b.LAB.id)
    return render(request,'Hospital/view_assigned_lab.html',{"data":a})


@login_required(login_url='/myapp/login/')
def Lab_report_view(request,id):
    l = Hospital_Assign_Lab.objects.filter(LAB=id)
    r = Report.objects.filter(ASSIGN_LAB__LAB=id)
    return render(request,'Hospital/lab_report_view.html',{"data":r})


@login_required(login_url='/myapp/login/')
def Assign_lab(request,id):
    hid = request.user
    h=Hospital.objects.get(LOGIN=hid)
    l = Lab.objects.filter(HOSPITAL=h)
    r=Assign_Hospital_to_Forensicrequest.objects.get(id=id)
    return render(request,'Hospital/assign_lab.html',{'data':l,'request':r})



def Assign_lab_post(request):
    l=request.POST['lab']
    r=request.POST['request']
    ll=Lab.objects.get(id=l)
    rr=Assign_Hospital_to_Forensicrequest.objects.get(id=r)
    rr.status='assigned to lab'
    rr.save()

    obj=Hospital_Assign_Lab()
    obj.ASSIGN=rr
    obj.LAB=ll
    obj.date =datetime.now()
    obj.status ="assigned"
    obj.save()
    return redirect('/myapp/Forensic_report_assigned/')


@login_required(login_url='/myapp/login/')
def Forensic_report_assigned(request):
    a = request.user
    b = Hospital.objects.get(LOGIN=a)
    c = Assign_Hospital_to_Forensicrequest.objects.filter(HOSPITAL=b)
    return render(request,'Hospital/forensic_report_assigned.html',{'data':c})


@login_required(login_url='/myapp/login/')
def Allocate_report(request):
    return render(request,'Hospital/allocate_report.html')




@login_required(login_url='/myapp/login/')
def Lab_home(request):
    return render(request,'Lab/index.html')

@login_required(login_url='/myapp/login/')
def Add_final_report(request,id):
    request.session['assignid'] = id
    return render(request,'Lab/add_final_report.html')

def Add_final_report_post(request):
    title = request.POST['title']
    details = request.POST['details']
    report = request.FILES['report']
    fs=FileSystemStorage()
    path=fs.save(report.name,report)
    # a=Lab.objects.get(LOGIN=request.user)
    b = Hospital_Assign_Lab.objects.get(id=request.session['assignid'])
    c=Report()
    c.date=datetime.now()
    c.status='Pending'
    c.title=title
    c.details=details
    c.report=path
    c.ASSIGN_LAB=b
    b.status = 'added'
    b.save()
    c.save()
    messages.success(request,'Report successfully added.....')
    return redirect('/myapp/Verify_forensic_report_hospital/')


@login_required(login_url='/myapp/login/')
def Verify_forensic_report_hospital(request):
    a = request.user
    b = Lab.objects.get(LOGIN=a)
    c = Hospital_Assign_Lab.objects.filter(LAB=b)
    return render(request,'Lab/verify_forensic_report_hospital.html',{'data':c})




@login_required(login_url='/myapp/login/')
def Doctor_home(request):
    return render(request,'Doctor/index.html')


@login_required(login_url='/myapp/login/')
def Allocated_report(request):
    obj = Doctor.objects.get(LOGIN=request.user)
    a = Allocatedreport.objects.filter(DOCTOR=obj)
    return render(request,'Doctor/allocated_report.html',{'data':a})


def Verify_report_doctor(request,id):
    # r = Allocatedreport.objects.get(id=id)
    # r.status='Verified'
    # r.save()
    # a = Report.objects.get(id=r.REPORT_id)
    # a.status='Verified by doctor'
    # a.save()
    allocated_report = Allocatedreport.objects.get(id=id)

    allocated_report.status = 'Verified'
    allocated_report.save()

    report = allocated_report.REPORT
    report.status = 'Verified by doctor'
    report.save()
    forensic_request = report.ASSIGN_LAB.ASSIGN.REQUEST
    assign_lab_request = report.ASSIGN_LAB.ASSIGN
    forensic_request.status = 'Verified by doctor'
    assign_lab_request.status = 'Verified by doctor'
    assign_lab_request.save()
    forensic_request.save()
    return redirect('/myapp/Allocated_report/')





def Police_login(request):
    username = request.POST['uname']
    password = request.POST['password']
    user = authenticate(request, username=username, password=password)

    if user is not None:
        if user.groups.filter(name="police").exists():
            login(request,user)
            return JsonResponse({
                'status': "ok",
                'message': 'logged in successfully',
                'lid': str(user.id)
            })
        else:
            return JsonResponse({'success': False, 'message': "User profile not found."})
    else:
        return JsonResponse({'success': False, 'message': "Invalid Username or password."})

def Police_add_case(request):
    lid = request.POST['lid']
    case = request.POST['case']
    details = request.POST['details']

    a = Case()
    a.case = case
    a.details = details
    a.date = datetime.now()
    a.status = 'pending'
    a.POLICE = Police.objects.get( LOGIN_id= lid)
    a.save()
    return JsonResponse({'status':'ok'})

def Police_view_case(request):
     lid = request.POST['lid']
     a = Police.objects.get(LOGIN_id=lid)
     b = Case.objects.filter(POLICE=a)

     data = []
     for i in b:
         data.append({
             'id' : i.id,
             'case' : str(i.case),
             'date' : str(i.date),
             'details' : str(i.details),
             'status' : str(i.status),
             'police' : str(i.POLICE.name),

         })

     return JsonResponse({'status':'success','data':data})


def Police_delete_case(request):
    cid=request.POST['cid']
    c=Case.objects.get(id=cid)
    c.delete()

    return JsonResponse({'status': 'success', 'data': 'deleted'})

#
# def Police_add_case_evidence(request):
#     cid = request.POST['cid']
#     title = request.POST['title']
#     details = request.POST['details']
#     files = request.FILES['files']
#
#     fs = FileSystemStorage()
#     path = fs.save(files.name, files)
#
#     evidence = Evidence()
#     evidence.title = title
#     evidence.date = datetime.now().date()
#     evidence.files = path
#     evidence.details = details
#     evidence.CASE = Case.objects.get(id=cid)
#     evidence.save()
#
#     return JsonResponse({'status': 'ok'})








def Police_view_case_dropdown(request):
    lid = request.POST['lid']
    police = Police.objects.get(LOGIN_id=lid)
    cases = Case.objects.filter(POLICE=police,status='pending')

    data = []
    for c in cases:
        data.append({
            'id': c.id,
            'case': c.case
        })

    return JsonResponse({'status': 'ok', 'data': data})

#
# def Police_view_case_evidence(request):
#     cid = request.POST['cid']
#     a = Case.objects.get(id=cid)
#     b = Evidence.objects.filter(CASE= a)
#
#     data = []
#     for i in b:
#         data.append({
#             'id': i.id,
#             'title': str(i.title),
#             'date': str(i.date),
#             'files': str(i.files.url),
#             'details': str(i.details),
#             'case': str(i.CASE.case),
#
#         })
#     print(data,'====================')
#     return JsonResponse({'status': 'ok', 'data': data})
#

def Police_view_lab(request):
    lid = request.POST['lid']
    a = Police.objects.get(LOGIN_id=lid)
    b = Forensicrequest.objects.filter(POLICE=a)
    g = Assign_Hospital_to_Forensicrequest.objects.filter(REQUEST__in=b)
    data =[]
    td= Hospital_Assign_Lab.objects.filter(ASSIGN__in=g)
    for t in td:
        data.append({
            'id' : t.id,
            'date': t.date,
            'status': str(t.status),
            'lab': str(t.LAB.name),
            'labemail': str(t.LAB.email),
            'labphone': str(t.LAB.phone),
            # 'evidence': str(t.ASSIGN.REQUEST.EVIDENCE.title),
            'case': str(t.ASSIGN.REQUEST.EVIDENCE.CASE.case),

        })
    print(data, '====================')
    return JsonResponse({'status': 'ok', 'data': data})



def Police_send_requests(request):
    eid = request.POST['eid']
    pid = request.POST['lid']
    title = request.POST['title']
    details = request.POST['details']
    print(eid)
    evidence_obj = Evidence.objects.get(bc_id=eid)
    evidence = Forensicrequest()

    evidence.title = title
    evidence.date = datetime.now().date()
    evidence.status = "pending"
    evidence.details = details
    evidence.EVIDENCE_id = evidence_obj.id
    evidence.POLICE = Police.objects.get(LOGIN_id=pid)
    evidence.save()
    return JsonResponse({'status': 'ok'})


def Police_view_case_evidence_status(request):
    lid = request.POST['lid']
    print("dfghjk",lid)
    a = Police.objects.get(LOGIN_id=lid)
    b =Forensicrequest.objects.filter(POLICE= a)

    data = []
    for i in b:
        data.append({
            'id':str(i.id),
            'evidence': str(i.EVIDENCE.title),
            'title': str(i.title),
            'details': str(i.details),
            'files': str(i.EVIDENCE.files.url) ,
            'date': str(i.date),
            'statusss': str(i.status),

        })
    print(data,'====================')
    return JsonResponse({'status': 'ok', 'data': data})





def logout_view(request):
    logout(request)
    return redirect('/myapp/login/')


import ipfshttpclient
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from datetime import datetime

def upload_file_to_ipfs(file_path):
    client = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001/http')  # Connect to local IPFS daemon or remote node
    res = client.add(file_path)
    cid = res['Hash']  # This is your IPFS hash
    return cid

def Police_add_case_evidence(request):
    # Get the case ID and officer
    cid = int(request.POST['cid'])
    officer = Police.objects.get(LOGIN=request.POST['lid'])

    # Get form data
    title = request.POST['title']
    details = request.POST['details']
    file = request.FILES['files']

    # Save file temporarily (for hashing and IPFS upload)
    fs = FileSystemStorage(location='/tmp/')
    filename = fs.save(file.name, file)
    file_path = fs.path(filename)

    # Upload to IPFS
    ipfs_cid = upload_file_to_ipfs(file_path)

    # Generate file hash (optional, can store for verification)
    file_hash = generate_file_hash(file_path)

    # Send evidence to blockchain
    receipt, bc_id = add_evidence_blockchain(
        title,
        details,
        ipfs_cid,       # store IPFS CID on blockchain
        str(datetime.now().date()),
        cid,
        officer.id,
    )

    # Save to Django database
    # Store IPFS hash in 'files', blockchain ID in 'bc_id'
    Evidence.objects.create(
        title=title,
        date=datetime.now().date(),
        files=ipfs_cid,      # store IPFS CID here
        details=details,
        file_hash=file_hash,  # store local SHA256 hash for verification
        tx_hash=receipt.transactionHash.hex(),
        bc_id=bc_id,          # store blockchain ID here
        CASE=Case.objects.get(id=cid)
    )

    # Return response
    return JsonResponse({
        'status': 'ok',
        'blockchain_id': bc_id,
        'tx_hash': receipt.transactionHash.hex(),
        'ipfs_cid': ipfs_cid
    })

from django.http import JsonResponse

# def Police_view_case_evidence(request):
#     lid = request.POST['plid']  # logged-in officer login
#     print(lid)
#     case_id = request.POST['cid']
#     # Get officer record
#     officer = Police.objects.get(LOGIN=lid)
#     officer_id = officer.id
#     case=Case.objects.get(POLICE=officer_id)
#     evidences = []
#     total = evidence_contract.functions.getTotalEvidences().call()
#     print('ttttttttttt',total)
#
#     # Loop through 1-based IDs
#     for eid in range(1, total + 1):
#         data = evidence_contract.functions.getEvidence(eid).call()
#         print('ttttttttttt', data)
#
#         # data = (id, title, details, fileHash, date, caseId, officerId)
#         if data[5] == case_id:  # check officerId matches
#             ipfs_cid = data[3]  # fileHash stored on blockchain
#             print(ipfs_cid)
#             # Build IPFS URL (fetch directly from IPFS gateway)
#             file_url = ipfs_cid
#
#             evidences.append({
#                 'id': eid,
#                 'title': data[1],
#                 'details': data[2],
#                 'file_url': file_url,
#                 'date': data[4],
#                 'case_id': data[5],
#                 'officer_id': data[6],
#                 'bc_id': eid,
#             })
#
#     return JsonResponse({'status': 'success', 'data': evidences})





def Police_view_case_evidence(request):
    lid = request.POST['plid']
    case_id = request.POST['cid']

    officer = Police.objects.get(LOGIN=lid)
    officer_id = officer.id

    # ✅ FIXED: use case_id + officer_id
    case = Case.objects.get(id=case_id, POLICE=officer_id)

    evidences = []
    total = evidence_contract.functions.getTotalEvidences().call()

    for eid in range(1, total + 1):
        data = evidence_contract.functions.getEvidence(eid).call()

        # ⚠️ Ensure same type (int vs str)
        if int(data[5]) == int(case.id):
            evidences.append({
                'id': eid,
                'title': data[1],
                'details': data[2],
                'file_url': data[3],
                'date': data[4],
                'case_id': data[5],
                'officer_id': data[6],
                'bc_id': eid,
            })

    return JsonResponse({'status': 'success', 'data': evidences})




from django.http import JsonResponse
from myapp.models import Hospital_Assign_Lab, Report

def Police_view_lab_report(request):

    lab_assign_id = request.POST.get('lab_assign_id')
    if not lab_assign_id:
        return JsonResponse({'status': 'error', 'message': 'lab_assign_id is required'}, status=400)

    lab_assign = Hospital_Assign_Lab.objects.get(id=lab_assign_id)

    reports = Report.objects.filter(ASSIGN_LAB=lab_assign)
    data = []

    for r in reports:
        data.append({
            'title': r.title,
            'details': r.details,
            'date': r.date.strftime("%Y-%m-%d"),
            'status': r.status,
            'report_file': request.build_absolute_uri(r.report.url) if r.report else None
        })

    return JsonResponse({'status': 'ok', 'data': data})


from django.http import JsonResponse
from .models import Hospital_Assign_Lab

def Police_close_case(request):
    lab_assign_id = request.POST['lab_assign_id']

    lab_assign = Hospital_Assign_Lab.objects.get(id=lab_assign_id)

    forensic_request = lab_assign.ASSIGN.REQUEST
    evidence = forensic_request.EVIDENCE
    case = evidence.CASE

    # Update case status
    case.status = "closed"
    case.save()
    lab_assign.status='closed'
    lab_assign.save()

    return JsonResponse({"status": "ok"})