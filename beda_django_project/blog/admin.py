from django.contrib import admin
from django.core.exceptions import PermissionDenied
from django.db.models import Max
from django.shortcuts import get_object_or_404
from django.urls import path, reverse
from django.utils.html import format_html

from .forms import ZakazkaForm
from .models import FotografieZakazky, NavstevaWebu, Post, Zakazka
from .views import odpoved_s_fotkou


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title",)


@admin.register(NavstevaWebu)
class NavstevaWebuAdmin(admin.ModelAdmin):
    list_display = ("datum", "pocet")
    ordering = ("-datum",)
    readonly_fields = ("datum", "pocet")


class FotografieZakazkyInline(admin.TabularInline):
    model = FotografieZakazky
    fields = ("nahled", "poradi", "popisek")
    readonly_fields = ("nahled",)
    extra = 0

    def has_add_permission(self, request, obj=None):
        return False

    @admin.display(description="Fotka")
    def nahled(self, obj):
        return format_html(
            '<img src="{}" alt="{}" width="100" loading="lazy">',
            reverse("admin:foto_zakazky_admin", args=[obj.pk]),
            obj.popisek,
        )


@admin.register(Zakazka)
class ZakazkaAdmin(admin.ModelAdmin):
    form = ZakazkaForm
    inlines = [FotografieZakazkyInline]
    list_display = ("nazev", "poradi", "zverejnit", "hvezdicky", "vytvoreno")
    list_editable = ("poradi",)
    list_filter = ("zverejnit",)
    search_fields = ("nazev",)
    fields = (
        "nazev",
        "popis",
        "recenze",
        "podpis",
        "hvezdicky",
        "nove_fotky",
        "poradi",
        "zverejnit",
    )

    def get_urls(self):
        return [
            path(
                "fotografie/<int:pk>/",
                self.admin_site.admin_view(self.nahled_fotky),
                name="foto_zakazky_admin",
            ),
            *super().get_urls(),
        ]

    def nahled_fotky(self, request, pk):
        fotka = get_object_or_404(
            FotografieZakazky.objects.select_related("zakazka"), pk=pk
        )
        if not self.has_view_or_change_permission(request, fotka.zakazka):
            raise PermissionDenied
        return odpoved_s_fotkou(fotka)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        nove_fotky = form.cleaned_data.get("nove_fotky")
        if not nove_fotky:
            return

        zakazka = form.instance
        poradi = zakazka.fotografie.aggregate(maximum=Max("poradi"))["maximum"] or 0
        for dalsi_poradi, soubor in enumerate(nove_fotky, poradi + 1):
            zakazka.fotografie.create(soubor=soubor, poradi=dalsi_poradi)
