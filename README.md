# Python Restaurant Menu Manager

[English](#english) | [Italiano](#italiano)

## English

A small Python practice project for organising restaurant menu categories and dishes. A command-line interface adds categories and dishes to a local SQLite database; a separate Tkinter window displays the saved menu.

The interface text is in Spanish. This is a menu exercise: it does not process orders, reservations or payments.

### Getting started

Python 3 and SQLite support are required; the graphical view also requires a Python installation with Tkinter and a graphical desktop. From the project directory, run:

```bash
python3 restaurante.py
```

Use the menu to add categories and dishes. To display the menu in a window, run from the same directory:

```bash
python3 restaurante_tk.py
```

Both programs use `restaurante.db` in the current working directory and create the tables if needed. The database is local, is excluded from Git, and is not included in the repository.

### Project history

The exercise was separated from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal). During separation, database access was shared between the two interfaces, SQL queries were parameterised and input validation was added. The original fixed example price was removed from the graphical view.

## Italiano

Un piccolo progetto Python di esercitazione per organizzare categorie e piatti di un menu. Un'interfaccia da riga di comando aggiunge categorie e piatti a un database SQLite locale; una finestra Tkinter separata mostra il menu salvato.

L'interfaccia è in spagnolo. È un esercizio per gestire un menu: non gestisce ordini, prenotazioni o pagamenti.

### Per iniziare

Sono necessari Python 3 e il supporto SQLite; la vista grafica richiede anche Tkinter e un desktop grafico. Dalla cartella del progetto, esegui:

```bash
python3 restaurante.py
```

Usa il menu per aggiungere categorie e piatti. Per mostrare il menu in una finestra, esegui dalla stessa cartella:

```bash
python3 restaurante_tk.py
```

Entrambi i programmi usano `restaurante.db` nella directory corrente e creano le tabelle se necessario. Il database è locale, è escluso da Git e non è incluso nel repository.

### Storia del progetto

L'esercizio è stato separato da [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal). Durante la separazione, l'accesso al database è stato condiviso tra le due interfacce, le query SQL sono state parametrizzate e sono stati aggiunti controlli sull'input. Il prezzo fisso di esempio è stato rimosso dalla vista grafica.
