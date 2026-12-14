from django.shortcuts import render
from apps.home.models import Category, Item, ItemImage


def main_page(request):
    categories = Category.objects.all()
    items = Item.objects.all()
    item_images = Category.objects.all()

    context = {
        "categories": categories,
        "items": items,
        "item_images": item_images
    }

    return render(request, "pages/index.html", context=context)

