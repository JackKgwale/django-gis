from django.contrib import admin
from .models import Farm, FieldBoundary, Crop

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'latitude')   # 3 columns
    search_fields = ('name', 'owner')
    list_filter = ('owner',)


@admin.register(FieldBoundary)
class FieldBoundaryAdmin(admin.ModelAdmin):
    list_display = ('area_name', 'farm',)  # you can add more if useful
    search_fields = ('area_name', 'farm__name')
    list_filter = ('farm',)
    raw_id_fields = ('farm',)


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('crop_type', 'farm', 'planted_area')
    list_filter = ('crop_type',)
    search_fields = ('crop_type', 'farm__name')
    raw_id_fields = ('farm',)


# Register your models here.
