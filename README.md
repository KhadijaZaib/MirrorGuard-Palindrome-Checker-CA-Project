# MirrorGuard-Palindrome-Checker-CA-Project
A custom 16-bit processor-based palindrome and mirrored data integrity checker using two stacks, XOR logic, CPU Sim, Logisim Evolution, and an integrated Python-based web application.
# MirrorGuard – Data Transmission Integrity Checker

## Computer Architecture Semester Project

**University:** Bahria University, Islamabad (H-11 Campus)  
**Department:** Computer Science  
**Course:** CSL 327 – Computer Architecture Lab  
**Semester:** Fall 2026  
**Submitted By:** Khadija Zaib  
**Registration No:** 09-134242-017  
**Submitted To:** Sir Ihtishaam  

## Project Overview

MirrorGuard is a custom 16-bit processor-based system designed to detect palindromes and verify the symmetry of mirrored data frames.

The project implements a two-stack, two-pointer palindrome-checking algorithm using a custom XOR instruction, indirect addressing, dedicated stack pointers, and conditional branching.

CPU Sim is used to simulate the processor architecture and execute assembly instructions, while Logisim Evolution models selected digital hardware components.

A web-based interface and Python backend provide integration with the native CPU Sim command-line engine.

## Project Objectives

- Design a custom 16-bit processor.
- Implement a 16-opcode instruction set.
- Develop two independent stack mechanisms.
- Implement XOR-based character comparison.
- Utilize indirect memory addressing.
- Demonstrate processor-level data validation.
- Integrate CPU Sim with a web-based interface.
- Model selected hardware components using Logisim.

## Processor Specifications

| Component | Specification |
|-----------|---------------|
| Processor Width | 16-bit |
| Address Width | 12-bit |
| RAM | 4096 x 16-bit words |
| Opcode Width | 4-bit |
| Opcode Capacity | 16 |
| Stack A Base | 0x200 |
| Stack B Base | 0x300 |
| Comparison Operation | XOR |
| Status Flags | Zero, Negative, Halt |

## System Architecture

Browser Frontend
        |
        v
Python Backend
        |
        v
Native CPU Sim CLI
        |
        v
Custom 16-bit Processor
        |
        v
Two Stacks + XOR + Zero Flag
        |
        v
Final Result

Logisim Evolution provides independent
hardware component verification.

## Technologies Used

- CPU Sim 4.0.11
- Logisim Evolution
- Assembly Language
- Python
- Java 8
- HTML5
- CSS3
- JavaScript
- Visual Studio Code
- Git and GitHub

## Working Principle

1. The user enters a data sequence.
2. A mirrored data frame is generated.
3. The Python backend passes the received frame to CPU Sim.
4. Stack A stores characters in forward order.
5. Stack B stores characters in reverse order.
6. Corresponding characters are popped and compared using XOR.
7. The processor returns the final result.
8. The web interface displays the corresponding status.

## Result Codes

| Code | Meaning |
|------|---------|
| 0 | Palindrome / Symmetry Verified |
| 1 | Not Palindrome / Data Mismatch |
| 2 | Invalid Input |

## Native CPU Sim Test Results

| Input | Result | Status |
|-------|--------|--------|
| 12344321 | 0 | Passed |
| 12349321 | 1 | Passed |

Both native CPU Sim command-line integration tests
were successfully executed.

## Installation and Execution

### Prerequisites

- Python 3
- Java 8
- CPU Sim 4.x
- Logisim Evolution
- Visual Studio Code

### Step 1: Clone the Repository

Clone or download this repository and open the
project folder in Visual Studio Code.

### Step 2: Configure CPU Sim

Run:

    python setup.py

Enter the extracted CPU Sim installation folder
and configure the Java executable when prompted.

### Step 3: Start the Backend

Run:

    python server.py

### Step 4: Open the Application

Open the local URL displayed in the terminal.

If port 8000 is unavailable, configure the server
to use another available port, such as 8081.

## Hardware Simulation

The Logisim project contains the following components:

- 16-bit XOR and Zero Flag Detector
- 12-bit Stack A Pointer Counter
- 12-bit Stack B Pointer Counter

These circuits demonstrate the hardware logic
corresponding to selected processor operations.

## Real-World Application

MirrorGuard demonstrates mirrored data-frame
symmetry checking as an educational application
of processor-based error detection.

Potential extensions include:

- Embedded data validation
- Communication error detection
- Industrial symmetry inspection
- DNA sequence analysis with reverse-complement logic
- Digital hardware verification

## Complex Computing Problem (CCP)

The project incorporates multiple computer
architecture concepts, including:

- Custom Instruction Set Architecture
- Register Transfer Language
- Microprogrammed Control Unit
- Memory Organization
- Stack Architecture
- Arithmetic Logic Unit
- Conditional Branching
- Indirect Addressing
- Software and Processor Integration

## Limitations and Future Enhancements

- Palindrome checking cannot detect every possible
  transmission error and is not a replacement for CRC.
- Complete processor integration in Logisim remains
  a future enhancement.
- Full cross-tool verification requires additional
  simulation testing.
- End-to-end browser testing requires successful
  local server launch.
- Future versions may include CRC verification,
  advanced processor monitoring, and FPGA implementation.

## Author

**Khadija Zaib**  
Registration No: 09-134242-017  
Department of Computer Science  
Bahria University, Islamabad

## Acknowledgment

Special thanks to Sir Ihtishaam for his guidance
throughout the Computer Architecture course.

---

Developed as part of the Computer Architecture
Semester Project – Fall 2026.
