// Guided example 1: "I don't know Go - ask the LLM to explain this file line by line."
// Paste this file into the chat together with the prompt from the README.
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"sync"
)

type Booking struct {
	Name  string `json:"name"`
	Time  string `json:"time"`
	Guest int    `json:"guests"`
}

var (
	mu       sync.Mutex
	bookings []Booking
)

func addBooking(w http.ResponseWriter, r *http.Request) {
	var b Booking
	if err := json.NewDecoder(r.Body).Decode(&b); err != nil {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}
	mu.Lock()
	defer mu.Unlock()
	bookings = append(bookings, b)
	w.WriteHeader(http.StatusCreated)
	fmt.Fprintf(w, "saved booking for %s\n", b.Name)
}

func main() {
	http.HandleFunc("/bookings", addBooking)
	fmt.Println("listening on :8080")
	http.ListenAndServe(":8080", nil)
}
