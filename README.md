# Port Scanner

A lightweight command-line port scanner built in Python as a learning project to explore network sockets, concurrent scanning, and how security scanners operate under the hood.

## Usage

Clone the repository and navigate into the project directory:

git clone https://github.com/RaAdlDev/Port-scanner.git
cd Port-scanner

Run the scanner against a target IP address:

python3 scann.py -p 1-10 -t 100 10.10.10.10

### Flags

* `-p`: Port range to scan (for example, `1-10`).
* `-t`: Number of worker threads to use (for example, `100`).

## Standard Libraries Used

* `argparse`: Parses command-line arguments and flags.
* `socket`: Opens network connections to check whether ports are reachable.
* `queue`: Coordinates port tasks safely across worker threads.
* `threading`: Runs multiple port checks concurrently to speed up scans.

## Goals

* Build a first cybersecurity tool from scratch and understand how a basic scanner works in practice.
* Learn how established scanners like `nmap` and Metasploit auxiliary scanners approach port scanning.
* Understand how command-line interface (CLI) tools are structured and invoked.

## Key Learnings

* Using `argparse` to design clean command-line options.
* Applying `threading` and task queues, and understanding why concurrency matters for scanning speed and responsiveness.

## Disclaimer

Only scan systems and networks that you own or have explicit authorization to test.