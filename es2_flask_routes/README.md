# Esercizio 2 — flask routes e slash finale su /about/

## Output di flask --app es2_flask_routes/app routes
| Endpoint | Methods | Rule |
| :--- | :--- | :--- |
| about | GET, HEAD, OPTIONS | /about/ |
| index | GET, HEAD, OPTIONS | / |
| static | GET, HEAD, OPTIONS | /static/<path:filename> |
| task | GET, HEAD, OPTIONS | /task/<int:id> |
| utente | GET, HEAD, OPTIONS | /utente/<nome> |

## Significato delle colonne e route static
- Endpoint: ...
- Methods: ...
- Rule: ...
- static: ...

## Confronto curl -i su /about e /about/
- GET /about -> ... (Location: http://127.0.0.1:5000/about/)
- GET /about/ -> 200 OK
