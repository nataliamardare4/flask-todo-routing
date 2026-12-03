# Esercizio 3 — Redirect (301) con url_for e abort(404)

## Risultati dei test con curl

- /vecchia-lista (curl.exe -i): restituisce 301 MOVED PERMANENTLY con header Location: /tasks/.
- /vecchia-lista (curl.exe -iL): segue il redirect (301) e arriva a /tasks/ con 200 OK e <h1>Elenco dei task</h1>.
- /task/2 (curl.exe -i): restituisce 200 OK con Studiare url_for e redirect.
- /task/99 (curl.exe -i): restituisce 404 NOT FOUND.
