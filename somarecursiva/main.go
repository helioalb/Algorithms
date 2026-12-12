package main

import "fmt"

func main() {
	a := []int{2, 4, 6}

	s := sum(a)
	fmt.Println(s)
}

func sum(a []int) int {
	if len(a) == 1 {
		return a[0]
	}

	return a[0] + sum(a[1:])
}
