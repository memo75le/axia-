package main

import (
	"fmt"
	"regexp"
)

func canonicalStatus(code string) (string, bool) {
	return code, regexp.MustCompile(`^MP[0-9]{2}$`).MatchString(code)
}

func main() {
	code, valid := canonicalStatus("MP01")
	fmt.Printf("Go: %s engineering-only=%t\n", code, valid)
}
