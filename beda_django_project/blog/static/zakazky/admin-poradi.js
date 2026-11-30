const seznam = document.querySelector("#result_list tbody");
const radky = Array.from(seznam?.rows ?? []);

if (radky.length > 1 && radky.every(radek => radek.querySelector(".field-poradi input[type=number]"))) {
    let presouvanyRadek = null;

    function aktualizovatPoradi() {
        Array.from(seznam.rows).forEach((radek, index) => {
            radek.querySelector(".field-poradi input[type=number]").value = index + 1;
        });
    }

    for (const radek of radky) {
        const bunka = radek.querySelector(".field-poradi");
        bunka.querySelector("input[type=number]").hidden = true;

        const uchyt = document.createElement("button");
        uchyt.type = "button";
        uchyt.draggable = true;
        uchyt.textContent = "↕";
        uchyt.title = "Přetáhnout nebo použít šipky nahoru a dolů";
        uchyt.setAttribute("aria-label", `Změnit pořadí: ${radek.querySelector(".field-nazev").textContent.trim()}`);
        uchyt.style.cursor = "grab";
        bunka.append(uchyt);

        uchyt.addEventListener("dragstart", event => {
            presouvanyRadek = radek;
            event.dataTransfer.effectAllowed = "move";
            event.dataTransfer.setData("text/plain", uchyt.getAttribute("aria-label"));
        });

        uchyt.addEventListener("dragend", () => {
            presouvanyRadek = null;
        });

        uchyt.addEventListener("keydown", event => {
            if (event.key === "ArrowUp" && radek.previousElementSibling) {
                event.preventDefault();
                radek.previousElementSibling.before(radek);
            } else if (event.key === "ArrowDown" && radek.nextElementSibling) {
                event.preventDefault();
                radek.nextElementSibling.after(radek);
            } else {
                return;
            }
            aktualizovatPoradi();
            uchyt.focus();
        });
    }

    seznam.addEventListener("dragover", event => {
        if (presouvanyRadek) {
            event.preventDefault();
        }
    });

    seznam.addEventListener("drop", event => {
        const cil = event.target.closest("tr");
        if (!presouvanyRadek || !cil || cil === presouvanyRadek) {
            return;
        }

        event.preventDefault();
        const hranice = cil.getBoundingClientRect();
        if (event.clientY < hranice.top + hranice.height / 2) {
            cil.before(presouvanyRadek);
        } else {
            cil.after(presouvanyRadek);
        }
        aktualizovatPoradi();
    });
}

