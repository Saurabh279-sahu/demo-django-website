from django.shortcuts import render, redirect
from django.shortcuts import HttpResponse
from myapp.models import formtbl, filetbl

# Create your views here.
def home(request):
    return render(request, template_name= "home.html")

def about(request):
    return render(request, template_name= "about.html")

def form(request):
    return render(request,template_name="form.html")

def formcode(request):
    a=request.POST.get("name")
    b=request.POST.get("Father")
    c=request.POST.get("Mobile")
    d=request.POST.get("email")
    e=request.POST.get("pass")

    #return HttpResponse({a,b,c,d,e}) #for checking

    formtbl.objects.create(Name=a,Father=b,Mobile=c,email=d,Password=e)
    return HttpResponse("Your data saved")

def formshow(request):
    data=formtbl.objects.all()
    return render(request,"formshow.html",{"fetchdata":data})

def formdelete(request,id):
    data=formtbl.objects.get(id=id)
    data.delete()
    return redirect("../formshow")

def formedit(request,id):
    data=formtbl.objects.get(id=id)
    return render(request,"formedit.html",{"fetchdata":data})

def formupdate(request):
    a=request.POST.get("name")
    b=request.POST.get("Father")
    c=request.POST.get("Mobile")
    d=request.POST.get("email")
    e=request.POST.get("password")
    f=request.POST.get("id")

    formtbl.objects.filter(id=f).update(Name=a,Father=b,Mobile=c,email=d,Password=e)
    return redirect("../formshow")

def fileupload(request):
    return render(request,"fileupload.html")

def fileuploadcode(request):
        a = request.FILES.get("name")
        filetbl.objects.create(filename=a)
        return HttpResponse("your file uploaaded 🗃️")   # ya kisi aur page par