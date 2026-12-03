# Esercizio 4 - Refactoring delle route in Flask

- index (GET): /
- tasks_pagina (GET): /tasks (defaults={'pagina': 1}) e /tasks/pagina/<int:pagina>
- dettaglio_task (GET): /task/<int:id> con abort(404)
- nuovo_task (GET, POST): /task/nuovo
