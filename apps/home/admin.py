from django.contrib import admin
from django.utils.html import format_html, format_html_join
from apps.home.models import Category, Item, ItemImage


class ItemImageInline(admin.TabularInline):
    model = ItemImage
    extra = 1
    max_num = 5
    readonly_fields = ["preview"]

    @admin.display(description="Превью")
    def preview(self, itemimage_object):
        if itemimage_object.id and itemimage_object.other_image:
            return format_html(
                "<img src='{}' height='60px'>", itemimage_object.other_image.url
            )
        return "-"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "created_at", "updaed_at"]
    list_filter = ["created_at", "updaed_at"]
    search_fields = ["id", 'name']
    readonly_fields = ["created_at", "updaed_at"]

    fieldsets = [
        ("Основное", {"fields": ["name"]}),
        ("Дополнительное", {"fields": ["created_at", "updaed_at"]}),
    ]


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    inlines = [ItemImageInline]

    list_display = [
        "brand", "name", "price", "category", "cashback", "preview"
    ]
    search_fields = ["id", 'name', "brand", "price", "size"]
    list_filter = ["category", "created_at", "updaed_at"]
    readonly_fields = ["created_at", "updaed_at"]

    fieldsets = [
        ("Основное", {"fields": ["category", 'name', "brand", "size"]}),
        ("Финансы", {"fields": ["price", "cashback"]}),
        ("Дополнительное", {"fields": ["image", "desc", "created_at", "updaed_at"]}),
    ]

    @admin.display(description="Превью")
    def preview(self, item_object):
        if item_object.id and item_object.image:
            return format_html(
                "<img src='{}' height='60px'>", item_object.image.url
            )
        return "-"


@admin.register(ItemImage)
class ItemImageAdmin(admin.ModelAdmin):
    list_display = ["item", "preview"]
    list_filter = ["item", "created_at", "updaed_at"]
    search_fields = ["id", "item"]

    @admin.display(description="Превью")
    def preview(self, itemimage_object):
        if itemimage_object.id and itemimage_object.other_image:
            return format_html(
                "<img src='{}' height='60px'>", itemimage_object.other_image.url
            )
        return "-"