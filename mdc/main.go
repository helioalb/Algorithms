package main

import "fmt"

func main() {
	m := mdc(1680, 640)
	fmt.Println(m)
}

func mdc(a, b int) int {

	if a == b {
		return a
	}
	
	if a > b {
		return mdc(a - b, b)
	} else {
		return mdc(a, b - a)
	}
}
