document.querySelectorAll("[data-posuv]").forEach(sekce => {
    const pas = sekce.querySelector("[data-posuv-pas]");
    const ovladani = sekce.querySelector("[data-posuv-ovladani]");
    const zpet = ovladani.querySelector("[data-zpet]");
    const dal = ovladani.querySelector("[data-dal]");

    const aktualizovat = () => {
        const konec = pas.scrollWidth - pas.clientWidth;
        ovladani.hidden = konec <= 1;
        zpet.disabled = pas.scrollLeft <= 1;
        dal.disabled = pas.scrollLeft >= konec - 1;
    };

    const posunout = smer => {
        const karty = pas.children;
        if (karty.length < 2) return;
        const krok = karty[1].offsetLeft - karty[0].offsetLeft;
        const behavior = matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth";
        pas.scrollBy({ left: smer * krok, behavior });
    };

    zpet.addEventListener("click", () => posunout(-1));
    dal.addEventListener("click", () => posunout(1));
    pas.addEventListener("scroll", aktualizovat, { passive: true });
    new ResizeObserver(aktualizovat).observe(pas);
    aktualizovat();
});
