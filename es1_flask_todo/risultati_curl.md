# Verifica richieste con curl -i

1. GET /task/3 -> Previsto: Task #3 (200) | Ottenuto: 200 OK con Task #3 e tipo int.
2. GET /task/abc -> Previsto: 404 Not Found | Ottenuto: 404 Not Found (corretto).
3. GET /task/-5 -> Previsto: 404 Not Found | Ottenuto: 404 Not Found (corretto).
4. POST / -> Previsto: lista to do | Ottenuto: 405 Method Not Allowed (la route accetta solo GET).
