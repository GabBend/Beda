from io import BytesIO
from uuid import uuid4

from django import forms
from django.core.files.base import ContentFile
from PIL import Image, ImageOps, UnidentifiedImageError

from .models import Zakazka


class ViceFotografii(forms.ClearableFileInput):
    allow_multiple_selected = True


class FotografieField(forms.FileField):
    widget = ViceFotografii(attrs={"accept": "image/jpeg,image/png,image/webp"})

    def clean(self, data, initial=None):
        fotografie = []
        for soubor in data or []:
            soubor = super().clean(soubor, initial)
            try:
                with Image.open(soubor, formats=["JPEG", "PNG", "WEBP"]) as obraz:
                    obraz = ImageOps.exif_transpose(obraz)
                    obraz.thumbnail((1920, 1920))
                    vystup = BytesIO()
                    obraz.save(vystup, format="WEBP", quality=85)
            except (UnidentifiedImageError, Image.DecompressionBombError, OSError, ValueError):
                raise forms.ValidationError(
                    "Fotku %(nazev)s se nepodařilo otevřít. Použijte JPG, PNG nebo WebP.",
                    params={"nazev": soubor.name},
                ) from None
            fotografie.append(ContentFile(vystup.getvalue(), name=f"{uuid4().hex}.webp"))
        return fotografie


class ZakazkaForm(forms.ModelForm):
    nove_fotky = FotografieField(
        label="Nahrát fotky", required=False,
        help_text="Vyberte více fotek najednou. Fotka s nejnižším pořadím bude hlavní.",
    )

    class Meta:
        model = Zakazka
        fields = "__all__"
