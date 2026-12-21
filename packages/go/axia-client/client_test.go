package axiaclient

import (
	"context"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestListPlatformsReadsPublicCatalogue(t *testing.T) {
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path != cataloguePath {
			t.Fatalf("unexpected request path: %s", r.URL.Path)
		}
		if r.Header.Get("Accept") != "application/json" {
			t.Fatalf("missing JSON Accept header")
		}
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"items":[{"code":"MP01","name":"AXIA Finance","description":"Wallet","status":"planned"}]}`))
	}))
	defer server.Close()

	client, err := NewClient(server.URL, server.Client())
	if err != nil {
		t.Fatal(err)
	}
	platforms, err := client.ListPlatforms(context.Background())
	if err != nil {
		t.Fatal(err)
	}
	if len(platforms) != 1 || platforms[0].Code != "MP01" {
		t.Fatalf("unexpected platforms: %#v", platforms)
	}
}

func TestListPlatformsReportsNonSuccessStatus(t *testing.T) {
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, _ *http.Request) {
		http.Error(w, "catalogue unavailable", http.StatusServiceUnavailable)
	}))
	defer server.Close()

	client, err := NewClient(server.URL, server.Client())
	if err != nil {
		t.Fatal(err)
	}
	if _, err := client.ListPlatforms(context.Background()); err == nil {
		t.Fatal("expected an error for non-success status")
	}
}

func TestNewClientRejectsRelativeURL(t *testing.T) {
	if _, err := NewClient("/api", nil); err == nil {
		t.Fatal("expected relative URL to be rejected")
	}
}
