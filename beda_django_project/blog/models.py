from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()

    def __str__(self):
        return self.title


class NavstevaWebu(models.Model):
    datum = models.DateField(unique=True)
    pocet = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-datum"]
        verbose_name = "návštěva webu"
        verbose_name_plural = "návštěvy webu"

    def __str__(self):
        return f"{self.datum}: {self.pocet}"


class Zakazka(models.Model):
    nazev = models.CharField("název", max_length=180)
    popis = models.TextField("popis", blank=True)
    recenze = models.TextField("poděkování zákazníka", blank=True)
    podpis = models.CharField("podpis zákazníka", max_length=100, blank=True)
    hvezdicky = models.PositiveSmallIntegerField(
        "hvězdičky",
        choices=[(pocet, str(pocet)) for pocet in range(1, 6)],
        null=True,
        blank=True,
    )
    poradi = models.PositiveIntegerField(
        "pořadí",
        default=1000,
        help_text="Nižší číslo zobrazí zakázku na webu dříve.",
    )
    zverejnit = models.BooleanField("zveřejnit", default=False)
    vytvoreno = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["poradi", "-vytvoreno", "-pk"]
        verbose_name = "zakázka"
        verbose_name_plural = "zakázky"

    def __str__(self):
        return self.nazev


class FotografieZakazky(models.Model):
    zakazka = models.ForeignKey(
        Zakazka,
        on_delete=models.CASCADE,
        related_name="fotografie",
    )
    soubor = models.ImageField(
        upload_to="zakazky/",
        width_field="sirka",
        height_field="vyska",
    )
    sirka = models.PositiveIntegerField()
    vyska = models.PositiveIntegerField()
    poradi = models.PositiveIntegerField("pořadí")
    popisek = models.CharField("popisek fotky", max_length=180, blank=True)

    class Meta:
        ordering = ["poradi", "pk"]
        verbose_name = "fotka zakázky"
        verbose_name_plural = "fotky zakázky"

    def __str__(self):
        return self.popisek or f"Fotka {self.poradi}"
