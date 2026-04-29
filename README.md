# 👁️ ARGUS: Distributed Graph Fraud Analytics

![Visitors](https://visitor-badge.laobi.icu/badge?page_id=ubaydaali.argus_golang)
[![Language: Golang](https://img.shields.io/badge/Language-Go-00ADD8.svg)](#)
[![Language: Python](https://img.shields.io/badge/Language-Python-3776AB.svg)](#)
[![Architecture: Polyglot IPC](https://img.shields.io/badge/Architecture-Polyglot_IPC-FF4B4B.svg)](#)
[![Field: Intelligence & AML](https://img.shields.io/badge/Field-Intelligence-0e1117.svg)](#)

## 🏛️ Executive Summary

**ARGUS** is an enterprise-grade intelligence platform designed to detect circular money flow and financial fraud rings (Layering/Integration phases of Money Laundering). 

Detecting circular patterns in a massive network of bank accounts is a computationally heavy Graph Theory problem. Traditional single-language stacks (like pure Python) choke under the immense memory and CPU requirements of deep graph traversal. ARGUS solves this by implementing a **Polyglot Architecture**, combining the rapid C2 (Command & Control) capabilities of Python with the hyper-concurrent raw processing power of Golang.

## 🧠 The Polyglot Architecture (Go + Python)

To achieve military-grade intelligence analytics, this system separates orchestration from execution:

* **The Engine (Golang):** A compiled, strictly-typed binary that builds massive adjacency lists in-memory. It utilizes hundreds of lightweight **Goroutines** to traverse the graph simultaneously, hunting for circular fraud anomalies without race conditions.
* **The IPC Bridge:** The Go engine outputs raw, structured JSON payloads directly to `stdout`, establishing a seamless Inter-Process Communication (IPC) pipeline.
* **The C2 Gateway (Python/Streamlit):** Python acts purely as an orchestrator. It parses the JSON payload from the Go engine and utilizes **Graphviz** to render complex topological intelligence maps in a high-end, dark-mode web dashboard.

## 🛠️ Key Technical Features

* **Hyper-Concurrency:** Leverages Go's native `sync.WaitGroup` and Channels for non-blocking graph traversal.
* **Dynamic Topology Mapping:** Extracts detected fraud rings and visualizes the money flow vectors automatically.
* **In-Memory Scale:** Capable of simulating and evaluating hundreds of thousands of nodes (Bank Accounts) and their relational edges dynamically.
* **Zero-Overhead Parsing:** Bypasses heavy database queries by performing raw algorithmic analysis directly in the CPU cache.

## ⚙️ Cloud Deployment

To deploy this intelligence engine on Linux/Cloud environments:
1. Ensure `golang` and `graphviz` are defined in your `packages.txt` for system-level dependencies.
2. Ensure `streamlit` and `graphviz` are in your `requirements.txt`.
3. The Python orchestrator (`app.py`) will automatically trigger the Go compiler (`go build`), execute the binary, and map the results in real-time.

## 👨‍💻 Executive Software Architect

Architected by **UBAYDA ALİ** to demonstrate the immense power of distributed systems, concurrency, and multi-language enterprise engineering.

* **LinkedIn:** [Connect with me](https://www.linkedin.com/in/ubayda-ali-95972a406/)
* **Portfolio & Consulting:** [onws.net](https://onws.net)
* **Android / Flutter Suite:** [Google Play Developer](https://play.google.com/store/apps/dev?id=6144802133360268430)
* **Email:** [admin@onws.net](mailto:admin@onws.net)

---
*Engineering systems that see what others miss.*
