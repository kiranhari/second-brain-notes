// Lecture 1 worked example — sequential word count, structured exactly like
// the Map/Reduce functions Robert Morris sketches on the whiteboard (~55:40-58:11
// in the lecture): a Map(key, value) that emits (word, "1") pairs, and a
// Reduce(key, values[]) that sums them. This version runs on ONE machine with
// NO network, NO GFS, and NO master/worker split — it exists so you can see the
// programmer-facing contract in isolation before Lab 1 makes you build the
// distributed MapReduce framework around it (worker processes, intermediate
// files, master coordination) that this file deliberately leaves out.
//
// Run it:  go run Lecture1-wordcount-sequential.go
package main

import (
	"fmt"
	"sort"
	"strings"
)

// KeyValue mirrors the (key, value) pairs the lecture says Map must emit.
type KeyValue struct {
	Key   string
	Value string
}

// Map takes a "file name" (key, ignored here, just like in the lecture) and the
// file's content (value), and emits one (word, "1") pair per word — exactly
// the simplest possible MapReduce job the lecture describes at 51:56.
func Map(filename, contents string) []KeyValue {
	words := strings.Fields(contents)
	kva := make([]KeyValue, 0, len(words))
	for _, w := range words {
		kva = append(kva, KeyValue{Key: strings.ToLower(w), Value: "1"})
	}
	return kva
}

// Reduce is called once per unique key with ALL the values any Map emitted for
// that key (57:21). For word count it only needs to count how many values it
// was handed — it never has to look at what they contain.
func Reduce(key string, values []string) string {
	return fmt.Sprintf("%d", len(values))
}

// runMapReduceSequentially is the part real MapReduce hides from the
// programmer: splitting input into "files", running Map on each, grouping
// (shuffling) the emitted pairs by key, and calling Reduce once per key.
// This is a single-threaded stand-in for what Lecture 1's master/worker
// servers do over a network and local disks.
func runMapReduceSequentially(inputs map[string]string) map[string]string {
	// 1. Map phase — run Map on every "input file".
	var intermediate []KeyValue
	for filename, contents := range inputs {
		intermediate = append(intermediate, Map(filename, contents)...)
	}

	// 2. Shuffle phase — group all values by key (the step the lecture says
	// requires real data movement in the distributed version, ~1:13:51).
	grouped := make(map[string][]string)
	for _, kv := range intermediate {
		grouped[kv.Key] = append(grouped[kv.Key], kv.Value)
	}

	// 3. Reduce phase — one call to Reduce per key.
	output := make(map[string]string)
	for key, values := range grouped {
		output[key] = Reduce(key, values)
	}
	return output
}

func main() {
	// Three "input files" matching the lecture's A/B/C walkthrough (52:26).
	inputs := map[string]string{
		"input1.txt": "a b",
		"input2.txt": "b",
		"input3.txt": "a c",
	}

	result := runMapReduceSequentially(inputs)

	keys := make([]string, 0, len(result))
	for k := range result {
		keys = append(keys, k)
	}
	sort.Strings(keys)

	fmt.Println("word\tcount")
	for _, k := range keys {
		fmt.Printf("%s\t%s\n", k, result[k])
	}
	// Expected output (matches the lecture's worked example):
	// a    2
	// b    2
	// c    1
}
