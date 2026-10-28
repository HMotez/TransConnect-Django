from django.http import HttpResponse
def homePage(request):
    return HttpResponse("welcome to home page")
def homePageWithName(request,name):
    return HttpResponse(f"welcome to home page, {name}")