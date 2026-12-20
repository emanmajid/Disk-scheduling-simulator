
# Disk Scheduling Simulator

## Project Overview

The Disk Scheduling Simulator is a Python-based command-line application that demonstrates and compares different disk scheduling algorithms used by operating systems.

The simulator accepts disk configuration details and a queue of pending requests, executes six disk scheduling algorithms, and displays the resulting service order and disk head movement.

## Features

- Interactive command-line interface.
- Implementation of six disk scheduling algorithms.
- Input validation for cylinder count, head position, request queue, and direction.
- Calculation of total and average head movement.
- Display of request service order and track movement sequence.
- Automated unit testing using Python's built-in unittest framework.

## Implemented Algorithms

The simulator supports the following algorithms:

1. **FCFS (First Come First Served):** Processes disk requests in the order they arrive.
2. **SSTF (Shortest Seek Time First):** Selects the pending request closest to the current disk head position.
3. **SCAN:** Moves the disk head in the selected direction, reverses direction, and serves remaining requests.
4. **C-SCAN (Circular SCAN):** Moves in one direction and returns to the opposite edge before continuing.
5. **LOOK:** Similar to SCAN, but reverses direction at the last pending request instead of travelling to the disk edge.
6. **C-LOOK (Circular LOOK):** Similar to C-SCAN, but wraps between the last and first pending requests.

## Technologies Used

- Python 3
- Visual Studio Code or any Python-compatible editor (optional)
- Ubuntu Linux
- Git and GitHub
- Python unittest framework

No external Python packages are required for the current command-line implementation.

## Project Structure

```text
Disk-scheduling-simulator/
│
├── README.md
├── Makefile
├── src/
│   ├── algorithms.py
│   ├── main.py
│   ├── models.py
│   └── validation.py
|
│── samples/
|   ├── sample_input.txt
|   └── sample_output.txt
|
|── docs/
|   |── ProjectSlides.pptx
|   |── Demo Video
|   |── Individual Contribution Form
|   └── OS_PROJECT_REPORT.pdf
|
└── tests/
    └── test_simulator.py
```

### File Description

- `algorithms.py`: Contains the six disk scheduling algorithm implementations.
- `main.py`: Provides the interactive command-line interface and displays simulation results.
- `models.py`: Defines the simulation result structure and calculates disk head movement.
- `validation.py`: Handles input validation.
- `test_simulator.py`: Contains automated unit tests for the scheduling algorithms and input validation.

## Requirements

- Python 3.7 or newer
- Ubuntu or another operating system with Python support
- Git (for cloning the repository)

## Installation and Setup on Ubuntu

### Step 1: Install Python and Git

Open the terminal and execute:

```bash
sudo apt update
sudo apt install python3 git -y
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/emanmajid/Disk-scheduling-simulator.git
```

### Step 3: Navigate to the Project Directory

```bash
cd Disk-scheduling-simulator
```

## Running the Simulator

From the project root directory, execute:

```bash
python3 src/main.py
```
### Optional `Makefile` Shortcuts

If `make` is installed (`sudo apt install make -y`), you can also use:

```bash
make run     # Run the interactive simulator
make sample  # Run using samples/sample_input.txt
make test    # Run the automated unit test suite
```

The application will ask the user to enter:

1. Number of cylinders.
2. Initial disk head position.
3. Disk request queue (comma-separated).
4. Initial direction (left or right).

The simulator then executes all six algorithms and displays their results.

### Example Input

```text
Number of cylinders: 200
Initial head position: 50
Request queue: 82, 170, 43, 140, 24, 16, 190
Initial direction: right
```
### Example Output (Sample)

```text
Results
FCFS
  Service order: 82 -> 170 -> 43 -> 140 -> 24 -> 16 -> 190
  Total head movement: 642 cylinders
  Average movement per request: 91.71 cylinders
  Track movement: 50 -> 82 -> 170 -> 43 -> 140 -> 24 -> 16 -> 190

SSTF
  Service order: 43 -> 24 -> 16 -> 82 -> 140 -> 170 -> 190
  Total head movement: 208 cylinders
  Average movement per request: 29.71 cylinders
  Track movement: 50 -> 43 -> 24 -> 16 -> 82 -> 140 -> 170 -> 190
```
*(Followed by formatted results for SCAN, C-SCAN, LOOK, and C-LOOK.)*

The application displays the results for each algorithm, including:

- Request service order.
- Total head movement in cylinders.
- Average movement per request.
- Track movement sequence.

## Calculations

**Total Head Movement**

Total head movement is calculated by adding the absolute differences between consecutive disk head positions in the movement sequence.

**Average Head Movement**

Average movement is calculated by dividing total head movement by the number of requests.

If the request queue is empty, the average movement is reported as zero.

**Movement Convention**

The simulator displays the circular return in C-SCAN's track sequence but excludes that edge-to-edge return from its total movement calculation. C-LOOK counts its wraparound movement in the total.

## Data Model & Algorithm Mechanics

Implemented in `src/models.py` and `src/algorithms.py` to standardize simulation outputs and model disk head behavior accurately:

### Simulation Data Model (`src/models.py`)
- **`SimulationResult` Dataclass:** Encapsulates the observable output of every algorithm (`algorithm`, `service_order`, `total_movement`, `average_movement`, and `track_sequence`) so all six algorithms share a uniform interface.
- **Movement Calculation (`finish_simulation`):** Computes total head movement by summing `|path[i] - path[i - 1]|` across consecutive cylinder visits and safely defaults average seek distance to `0.0` when the queue is empty.

### Algorithm Implementation Details (`src/algorithms.py`)
- **Deterministic Tie-Breaking (SSTF):** Resolves equal-distance seek ties by selecting the request that appeared earliest in the input queue.
- **Same-Cylinder Requests:** Requests located at the initial head position (`r == head`) are serviced immediately at the start of the sequence with zero head movement.
- **Conditional Edge Sweeps (SCAN & C-SCAN):** Sweeps to the physical boundary (`0` or `cylinders - 1`) only when pending requests exist on the opposite side that require a reverse or circular jump.
- **Circular Return vs. Wraparound (C-SCAN vs. C-LOOK):** C-SCAN includes the edge-to-edge jump in `track_sequence` for visibility while subtracting `cylinders - 1` from `total_movement`, whereas C-LOOK counts the direct jump between the outermost requests as physical movement.
 
## Input Validation & CLI Handling

Implemented in `src/validation.py` and `src/main.py` to ensure reliable user interaction and prevent invalid inputs from affecting simulation metrics:

- **Disk Size Validation:** Ensures the total number of cylinders is a positive integer greater than `0`.
- **Head & Request Range Checks:** Confirms that the initial head position and every requested cylinder are valid integers within `0` to `cylinders - 1` (rejecting negative numbers, out-of-range cylinders, non-integers, and boolean values).
- **Direction Normalization:** Trims extra whitespace and accepts `"left"` or `"right"` regardless of capitalization.
- **Interactive Re-Prompting & Graceful Exit:** Re-prompts the user until valid input is provided, supports blank queues for empty-queue testing, and handles `Ctrl + C` / `EOFError` cleanly without displaying raw tracebacks.
- **Result Formatting:** Presents each algorithm's service order, total cylinder movement, average seek distance (rounded to two decimal places), and complete track movement sequence.


## Automated Testing

The project includes automated unit tests written using Python's built-in `unittest` framework.

The tests cover:

- Empty request queues.
- Single disk requests.
- Duplicate requests.
- Requests at the initial head position.
- Boundary cylinder requests.
- Invalid head positions and requests.
- Directional algorithm request servicing.

### Running the Tests

From the project root directory, execute:

```bash
python3 -m unittest discover -s tests -v
```

The command runs the test suite and displays the results of individual tests.

A successful run displays:

```text
Ran 7 tests

OK
```

## Project Objective

The objective of this project is to demonstrate the working principles of different disk scheduling algorithms and understand how they affect disk head movement and request servicing.

The simulator provides a practical way to observe and compare the behavior of these algorithms through an interactive command-line application.

## Conclusion

The Disk Scheduling Simulator demonstrates six disk scheduling algorithms through a Python-based application. It provides an interactive interface, input validation, movement calculations, and automated testing.

The project helps illustrate how different scheduling strategies organize disk requests and influence overall head movement.
