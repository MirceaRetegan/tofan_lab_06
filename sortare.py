"""
Laborator 6 - Algoritmi de sortare
Citeste din date.txt:
    linia 1: numere intregi separate prin spatii
    linia 2: numele algoritmului (Insertion sau Merge)
Scrie rezultatul in acelasi fisier, sub cele doua linii de intrare.
"""

import os

NUME_FISIER = "date.txt"


def insertion_sort(lista):
    """Sorteaza crescator prin insertie. Returneaza o lista noua."""
    rezultat = lista[:]
    for i in range(1, len(rezultat)):
        cheie = rezultat[i]
        j = i - 1
        while j >= 0 and rezultat[j] > cheie:
            rezultat[j + 1] = rezultat[j]
            j -= 1
        rezultat[j + 1] = cheie
    return rezultat


def merge_sort(lista):
    """Sorteaza crescator prin interclasare (divide et impera)."""
    if len(lista) <= 1:
        return lista[:]
    mijloc = len(lista) // 2
    stanga = merge_sort(lista[:mijloc])
    dreapta = merge_sort(lista[mijloc:])
    return interclasare(stanga, dreapta)


def interclasare(stanga, dreapta):
    """Uneste doua liste sortate intr-una singura sortata."""
    rezultat = []
    i = j = 0
    while i < len(stanga) and j < len(dreapta):
        if stanga[i] <= dreapta[j]:
            rezultat.append(stanga[i])
            i += 1
        else:
            rezultat.append(dreapta[j])
            j += 1
    rezultat.extend(stanga[i:])
    rezultat.extend(dreapta[j:])
    return rezultat


# numele din fisier (scris cu litere mici) -> (eticheta, functia)
ALGORITMI = {
    "insertion": ("Insertion", insertion_sort),
    "merge": ("Merge", merge_sort),
}


def citeste_date(nume_fisier):
    """Citeste primele doua linii. Returneaza (linia1, linia2, numere, cheie_algoritm)
    sau ridica ValueError / FileNotFoundError cu un mesaj clar."""
    if not os.path.isfile(nume_fisier):
        raise FileNotFoundError(f"Fisierul '{nume_fisier}' nu exista.")

    with open(nume_fisier, "r", encoding="utf-8") as f:
        linii = f.read().splitlines()

    if len(linii) < 2:
        raise ValueError("Fisierul trebuie sa contina cel putin doua linii "
                         "(numerele si numele algoritmului).")

    linia1, linia2 = linii[0].strip(), linii[1].strip()

    if not linia1:
        raise ValueError("Linia 1 nu contine niciun numar.")

    numere = []
    for element in linia1.split():
        try:
            numere.append(int(element))
        except ValueError:
            raise ValueError(f"Valoarea '{element}' nu este un numar intreg valid.")

    cheie = linia2.lower()
    if cheie not in ALGORITMI:
        disponibili = ", ".join(eticheta for eticheta, _ in ALGORITMI.values())
        raise ValueError(f"Algoritmul '{linia2}' nu este implementat. "
                         f"Alegeti unul dintre: {disponibili}.")

    return linia1, linia2, numere, cheie


def scrie_rezultat(nume_fisier, linia1, linia2, eticheta, rezultat):
    """Rescrie fisierul: cele doua linii initiale + linia cu rezultatul.
    Rezultatele vechi sunt inlocuite, ca sa nu se acumuleze la rulari repetate."""
    linie_rezultat = f"{eticheta}: " + " ".join(str(x) for x in rezultat)
    with open(nume_fisier, "w", encoding="utf-8") as f:
        f.write(f"{linia1}\n{linia2}\n{linie_rezultat}\n")
    return linie_rezultat


def main():
    try:
        linia1, linia2, numere, cheie = citeste_date(NUME_FISIER)
    except (FileNotFoundError, ValueError) as eroare:
        print(f"Eroare: {eroare}")
        return

    eticheta, functie_sortare = ALGORITMI[cheie]
    rezultat = functie_sortare(numere)
    linie = scrie_rezultat(NUME_FISIER, linia1, linia2, eticheta, rezultat)
    print(f"Rezultat scris in {NUME_FISIER}: {linie}")


if __name__ == "__main__":
    main()
