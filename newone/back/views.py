from django.shortcuts import render, redirect
from .forms import *

def homepage(request):

    return render (request, 'index.html')

def aboutpage(request):

    return render (request, 'about.html')

def servicepage(request):

    return render (request, 'service.html')

def addingpage(request):
    context = {
        'form': TeamForm()
    }

    if request.method == "POST":

        form = TeamForm(request.POST)
        
        if form.is_valid():

            form.save()

    return render (request, 'add.html', context)


def listpage(request):

    context = {
        'players_list' : TeamSheet.objects.all 
    }

    return render(request,'list.html',context)

def delete_player(request,id):
    players = TeamSheet.objects.get(id = id)
    players.delete()

    return redirect('/back/list/')

def update_player(request,id):
    alter = TeamSheet.objects.get(id = id)
    context = {
        "form" : TeamForm(instance=alter)
    }

    if request.method == "POST":
        form = TeamForm(request.POST,instance=alter)

        if form.is_valid():

            form.save()
            
            return redirect('/back/list/')

    return render(request, 'add.html', context)
        