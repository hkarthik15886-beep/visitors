from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def result(request):
    username = request.GET.get('username')
    form_data = request.GET.dict()  # full form data as dictionary

    context = {
        'username': username,
        'form_data': form_data
    }
    return render(request, 'result.html', context)