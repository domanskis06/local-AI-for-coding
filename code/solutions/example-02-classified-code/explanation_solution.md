Here is your explanation:

- Small Go REST service for the clinic: one endpoint, `POST /refunds`, port 8080.
- Not POST -> `405 POST only`.
- Body must be JSON `{patient, amount}`; invalid JSON -> `400 bad json`.
- If amount > 100 -> `403 manager approval needed`.
- Otherwise -> `200` and the clinic pays from its bank account (`clinicIBAN`). The VAT number and gateway key are secrets stored in the code.

```
curl -X POST localhost:8080/refunds -d '{"patient":"P-1042","amount":500}'
```
