package main

import (
	"fmt"
)

func main() {
	var n int
	fmt.Scan(&n)

	starts := make([]int, n)
	ends := make([]int, n)

	for i := 0; i < n; i++ {
		fmt.Scan(&starts[i], &ends[i])
	}

	minTime := starts[0]
	maxTime := ends[0]

	for i := 1; i < n; i++ {
		if starts[i] < minTime {
			minTime = starts[i]
		}
		if ends[i] > maxTime {
			maxTime = ends[i]
		}
	}

	bestCount := -1
	bestTime := minTime

	for t := minTime; t <= maxTime; t++ {
		count := 0
		for i := 0; i < n; i++ {
			if t >= starts[i] && t <= ends[i] {
				count++
			}
		}
		if count > bestCount {
			bestCount = count
			bestTime = t
		}
	}

	fmt.Println(bestTime)
}
