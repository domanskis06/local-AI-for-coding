Here is your explanation:

- **/refunds**: Receives a POST request to process a refund.
- **POST only**: Responds with 405 Method Not Allowed if the request method is not POST.
- **Bad JSON**: Responds with 400 Bad Request if the JSON payload is malformed.
- **Manager Approval Needed**: Responds with 403 Forbidden if the refund amount exceeds 100.
- **Refund Sent**: Sends the refund to the clinic's IBAN.