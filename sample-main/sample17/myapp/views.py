from django.shortcuts import render, redirect, get_object_or_404
from .models import Item

# List items
def item_list(request):
    items = Item.objects.all()
    return render(request, 'myapp/item_list.html', {'items': items})

# Delete item
def delete_item(request, id):
    item = get_object_or_404(Item, id=id)
    item.delete()
    return redirect('item_list')