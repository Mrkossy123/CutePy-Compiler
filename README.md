# CutePy-Compiler
Compiler for the CutePy language in Python, including lexical analysis, parsing, intermediate code generation, symbol table construction, and final assembly code generation

# CutePy Compiler

Compiler for the CutePy language, implemented in Python.

## Περιγραφή
Η παρούσα εργασία αφορά την υλοποίηση ενός μεταφραστή για την εικονική γλώσσα **CutePy**, με χρήση της γλώσσας **Python**.

Ο μεταφραστής υλοποιεί τα βασικά στάδια ενός compiler:
- λεκτική ανάλυση
- συντακτική ανάλυση
- παραγωγή ενδιάμεσου κώδικα
- υλοποίηση πίνακα συμβόλων
- παραγωγή τελικού assembly κώδικα

## Υλοποιημένα Στάδια
1. Λεκτική ανάλυση
2. Συντακτική ανάλυση
3. Παραγωγή ενδιάμεσου κώδικα
4. Πίνακας συμβόλων
5. Παραγωγή τελικού κώδικα

## Αρχεία Repository
- `cutePy_Compilers_project.py` — κύρια υλοποίηση του compiler
- `Report_compilers.pdf` — αναφορά εργασίας
- `*.cpy` — αρχεία εισόδου της γλώσσας CutePy, εφόσον περιλαμβάνονται

## Απαιτήσεις
- Python 3
- Ένα αρχείο εισόδου με κατάληξη `.cpy`

## Εκτέλεση
Το πρόγραμμα εκτελείται από το terminal / command prompt και δέχεται ως όρισμα ένα αρχείο CutePy (`.cpy`).

### Βασική μορφή εκτέλεσης
```bash
python cutePy_Compilers_project.py program.cpy
