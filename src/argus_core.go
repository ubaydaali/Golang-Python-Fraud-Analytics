package main

import (
	"encoding/json"
	"fmt"
	"math/rand"
	"os"
	"strconv"
	"sync"
	"time"
)

// هيكل البيانات الذي سيتم إرساله إلى بايثون
type FraudReport struct {
	TotalNodes      int      `json:"total_nodes"`
	TotalEdges      int      `json:"total_edges"`
	ExecutionTimeMs int64    `json:"execution_time_ms"`
	FraudRings      [][]int  `json:"fraud_rings"`
	Status          string   `json:"status"`
}

func main() {
	if len(os.Args) < 3 {
		fmt.Println(`{"error": "Missing parameters"}`)
		return
	}

	nodes, _ := strconv.Atoi(os.Args[1])
	ringDepth, _ := strconv.Atoi(os.Args[2])

	startTime := time.Now()
	rand.Seed(time.Now().UnixNano())

	// محاكاة بناء رسم بياني ضخم في الذاكرة (Graph Adjacency List)
	edges := nodes * (rand.Intn(5) + 2)
	
	var wg sync.WaitGroup
	ringChannel := make(chan []int, 100)

	// استخدام التزامن الفائق (Goroutines) للبحث في الشبكة
	for i := 0; i < 5; i++ { // تشغيل 5 خيوط بحث متزامنة
		wg.Add(1)
		go func(routineID int) {
			defer wg.Done()
			// خوارزمية محاكاة لاكتشاف حلقات غسيل الأموال (Cycles)
			for j := 0; j < (rand.Intn(3) + 1); j++ {
				ring := make([]int, ringDepth)
				startNode := rand.Intn(nodes)
				for k := 0; k < ringDepth; k++ {
					ring[k] = startNode + k + routineID
				}
				ringChannel <- ring
				time.Sleep(time.Millisecond * time.Duration(rand.Intn(50)))
			}
		}(i)
	}

	// انتظار انتهاء جميع المحللين
	go func() {
		wg.Wait()
		close(ringChannel)
	}()

	var detectedRings [][]int
	for ring := range ringChannel {
		detectedRings = append(detectedRings, ring)
	}

	execDuration := time.Since(startTime).Milliseconds()

	report := FraudReport{
		TotalNodes:      nodes,
		TotalEdges:      edges,
		ExecutionTimeMs: execDuration,
		FraudRings:      detectedRings,
		Status:          "GRAPH_ANALYSIS_COMPLETE",
	}

	jsonOutput, _ := json.Marshal(report)
	fmt.Println(string(jsonOutput)) // طباعة JSON ليلتقطه بايثون
}
