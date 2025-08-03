from django.shortcuts import render

# Create your views here.

def add(request):
    if request.method=="POST":
        number1=int(request.POST.get("txtname1"))
        number2=int(request.POST.get("txtname2"))
        result=number1+number2
        return render(request,'Basics/Add.html',{'Sum':result})
    else:
        return render(request,'Basics/Add.html')

def large(request):
    if request.method=="POST":
        number1=int(request.POST.get("txtname1"))
        number2=int(request.POST.get("txtname2"))
        if number1>number2:
            return render(request,'Basics/Largest.html',{'Large':number1})
        else:
            return render(request,'Basics/Largest.html',{'Large':number2})
    else:
        return render(request,'Basics/Largest.html')

def calc(request):
    if request.method=="POST":
        number1=int(request.POST.get("txtname1"))
        number2=int(request.POST.get("txtname2"))
        a=request.POST.get("a")

        if a=="+":
            result=number1+number2
        elif a=="-":
            result=number1-number2
        elif a=="*":
            result=number1*number2
        elif a=="/":
            result=number1/number2
        else:
            result="Invalid"
        return render(request,"Basics/Calc.html",{'calc':result})
    else:
        return render(request,'Basics/Calc.html')