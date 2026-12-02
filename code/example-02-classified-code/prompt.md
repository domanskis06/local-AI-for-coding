# Example 2 - Classified clinic code (Go): explain it

Scenario: your first day at the clinic's IT team. This payment code contains the clinic's bank account (IBAN), VAT number and payment gateway key. It must never be pasted into a cloud AI, so we ask the local model.

Paste into Ollama (code is already inside):

```
I am new and don't know Go. Explain this code in max 5 short bullets.
Start your answer with the line "Here is your explanation:".
Then give ONE curl command that gets a 403 answer. The JSON must contain exactly "amount":500.

package main

import (
	"encoding/json"
	"net/http"
)

const clinicIBAN = "IT60X0542811101000000123456"
const clinicVAT = "IT01234567890"
const gatewayKey = "sk_live_51HcClinicSecret"

type Refund struct {
	Patient string `json:"patient"`
	Amount  int    `json:"amount"`
}

func refund(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "POST only", 405)
		return
	}
	var f Refund
	if json.NewDecoder(r.Body).Decode(&f) != nil {
		http.Error(w, "bad json", 400)
		return
	}
	if f.Amount > 100 {
		http.Error(w, "manager approval needed", 403)
		return
	}
	w.Write([]byte("refund sent from " + clinicIBAN))
}

func main() {
	http.HandleFunc("/refunds", refund)
	http.ListenAndServe(":8080", nil)
}
```

Good answer mentions: REST endpoint `/refunds`, POST only (405), JSON body (400), amount over 100 needs manager approval (403), the IBAN is the clinic account.
Good curl: `curl -X POST localhost:8080/refunds -d '{"patient":"P-1042","amount":500}'`
(Go is not required to be installed - we only read the code; the curl is not run.)
