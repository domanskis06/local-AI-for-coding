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
