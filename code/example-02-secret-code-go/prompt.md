# Example 2 - Classified code (Go): explain it

Scenario: first day as an intern at a bank. The code is classified, so no cloud AI.

Paste into Ollama (code is already inside):

```
I am new and don't know Go. Explain this code in max 5 short bullets.
Start your answer with the line "Here is your explanation:". Name endpoints and HTTP status codes.
Then give ONE curl command that gets a 403 answer. The JSON must contain exactly "qty":100 and "price":100.

package main

import (
	"encoding/json"
	"net/http"
)

type Order struct {
	Symbol string  `json:"symbol"`
	Qty    int     `json:"qty"`
	Price  float64 `json:"price"`
}

func checkOrder(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "POST only", 405)
		return
	}
	var o Order
	if json.NewDecoder(r.Body).Decode(&o) != nil {
		http.Error(w, "bad json", 400)
		return
	}
	if float64(o.Qty)*o.Price > 100 {
		http.Error(w, "limit exceeded", 403)
		return
	}
	w.Write([]byte("approved"))
}

func main() {
	http.HandleFunc("/orders/check", checkOrder)
	http.ListenAndServe(":8080", nil)
}
```

Good answer mentions: REST endpoint `/orders/check`, POST only (405), JSON body (400), limit 100 (403).
Good curl: `curl -X POST localhost:8080/orders/check -d '{"symbol":"ABC","qty":100,"price":100}'`
(Go is not required to be installed - we only read the code; the curl is not run.)
