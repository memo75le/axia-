# AXIA Go client

Small standard-library-only Go client for the public AXIA platform catalogue.
It calls `GET /api/v1/catalogue/platforms`; it does not access private APIs or credentials.

```go
client, err := axiaclient.NewClient("https://axia.example", nil)
if err != nil {
    return err
}
platforms, err := client.ListPlatforms(ctx)
```

Run tests with `go test ./...` from this directory.
