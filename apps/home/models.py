from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updaed_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(BaseModel):
    name = models.CharField(
        max_length=150
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Item(BaseModel):
    image = models.ImageField(upload_to="item/")
    brand = models.CharField(max_length=150)
    name = models.CharField(max_length=150)
    desc = models.TextField(max_length=500)
    price = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    size = models.CharField(
        max_length=150, 
        help_text="Укажите размеры через запятую (XS, S, M, L, XL, 2XL)"
    )
    cashback = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} {self.brand}"

    class Meta:
        verbose_name = "Товар" 
        verbose_name_plural = "Товары" 


class ItemImage(BaseModel):
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    other_image = models.ImageField(upload_to="item/other/")

    def __str__(self):
        return f"{self.item.id} {self.item.name} {self.item.brand}"

    class Meta:
        verbose_name = "Другое изображения"
        verbose_name_plural = "Другие изображении"