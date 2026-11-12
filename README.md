# tofan_lab_06 – Laborator 6: Algoritmi de sortare

Aplicație Python care sortează crescător o listă de numere întregi folosind algoritmul ales în `date.txt`.

## Algoritmi implementați
- **Insertion Sort** – `insertion_sort()`
- **Merge Sort** – `merge_sort()` (+ `interclasare()`)

Nu se folosesc `sorted()` sau `list.sort()`.

## Format `date.txt`
```
7 8 2 3 4 5
Merge
```
- linia 1: numere întregi separate prin spații
- linia 2: `Insertion` sau `Merge` (nu contează majusculele)

## Rulare
```
python sortare.py
```
Rezultatul se adaugă sub cele două linii de intrare:
```
7 8 2 3 4 5
Merge
Merge: 2 3 4 5 7 8
```

## Validări
- fișierul `date.txt` lipsește
- fișierul are mai puțin de două linii
- linia 1 e goală sau conține valori care nu sunt numere întregi
- algoritmul nu e unul dintre cei implementați

Pentru fiecare caz se afișează un mesaj de eroare clar, iar fișierul nu se modifică.

## Jira
Proiect Kanban **Laborator 6**: câte un task pentru fiecare algoritm, unul pentru citire/selecție/scriere și un Bug.
