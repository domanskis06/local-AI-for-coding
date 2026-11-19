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
	if float64(o.Qty)*o.Price > 1000 {
		http.Error(w, "limit exceeded", 403)
		return
	}
	w.Write([]byte("approved"))
}

func main() {
	http.HandleFunc("/orders/check", checkOrder)
	http.ListenAndServe(":8080", nil)
}
