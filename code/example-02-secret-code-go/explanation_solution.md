- Small Go REST service: one endpoint, `POST /orders/check`, port 8080.
- Not POST -> `405 POST only`.
- Body must be JSON `{symbol, qty, price}`; invalid JSON -> `400 bad json`.
- If qty * price > 1,000 -> `403 limit exceeded`.
- Otherwise -> `200 approved`.

```
curl -X POST localhost:8080/orders/check -d '{"symbol":"ABC","qty":100,"price":500}'
```
