from django.template import loader
from django.views import View
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import TodoList, TodoItem

class HomeView(View):
    def get(self, request):
        lists = TodoList.objects.all()
        return render(request, 'home.html', {'lists': lists})

    def post(self, request):
    
        if 'list_name' in request.POST:
            list_name = request.POST.get('list_name', '').strip()

            if list_name and not TodoList.objects.filter(name__iexact=list_name).exists():
                TodoList.objects.create(name=list_name)

        # DELETE TODO LIST
        elif 'delete_list' in request.POST:
            TodoList.objects.filter(id=request.POST.get('delete_list')).delete()

        return redirect('home')


    
class TodoDetailView(View):

    def get(self, request, pk):
        todo_list = get_object_or_404(TodoList, id=pk)
        edit_item_id = request.GET.get('edit')

        return render(request,'todo_detail.html',{'list': todo_list,'edit_item_id': edit_item_id})

    def post(self, request, pk):
        todo_list = get_object_or_404(TodoList, id=pk)

        # ADD TODO ITEM (NO DUPLICATES IN SAME LIST)
        if 'item_title' in request.POST:
            title = request.POST.get('item_title', '').strip()

            if title and not TodoItem.objects.filter(
                todo_list=todo_list,
                title__iexact=title
            ).exists():
                TodoItem.objects.create(
                    title=title,
                    todo_list=todo_list
                )

        # DELETE TODO ITEM
        elif 'delete_item' in request.POST:
            TodoItem.objects.filter(
                id=request.POST.get('delete_item')
            ).delete()

        # UPDATE TODO ITEM (NO DUPLICATES AFTER UPDATE)
        elif 'update_item' in request.POST:
            item_id = request.POST.get('update_item')
            new_title = request.POST.get('new_title', '').strip()

            if new_title and not TodoItem.objects.filter(
                todo_list=todo_list,
                title__iexact=new_title
            ).exclude(id=item_id).exists():
                TodoItem.objects.filter(
                    id=item_id
                ).update(title=new_title)

        return redirect('todo-detail', pk=pk)