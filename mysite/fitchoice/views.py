from django.shortcuts import render

# This function sends the index.html file to the user's screen
def index(request):
    return render(request, 'fitchoice/index.html')