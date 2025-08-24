# MACAW Protocol Project Structure

This repository contains implementations and simulations of the MACAW protocol, organized as follows:

- `basic/` — Contains the basic MACAW protocol implementations:
  - `cpp/` — C++ source and executable
  - `python/` — Python script
  - `output/` — Output files from basic implementations
- `modified/` — Contains the modified MACAW protocol implementations:
  - `cpp/` — C++ source and executable
  - `python/` — Python script
  - `output/` — Output files from modified implementations

Additional files:

- `MACAW_flowchart.txt` — Flowchart or notes for the protocol
- Log files (e.g., `NodeA_macaw_log.txt`, etc.) — Output logs from simulations

## Code File Details and Logic

### basic/cpp/macaw_basic.cpp

- Simulates the basic MACAW protocol in C++.
- Each node:
  - Senses the channel (randomly idle or busy)
  - Sends RTS (Request to Send)
  - Waits for CTS (Clear to Send)
  - Sends DATA
  - Waits for ACK
- Uses exponential backoff if transmission fails (doubles wait time up to a max).
- Main logic: loop until successful transmission, logging each step.

### basic/python/macaw_simulation.py

- Python version of the basic MACAW protocol simulation.
- Follows the same logic as the C++ version: sense channel, RTS/CTS handshake, DATA/ACK, exponential backoff.
- Uses print statements for output and random choices to simulate channel and packet success/failure.

### modified/cpp/modified_macaw.cpp

- C++ simulation of a modified MACAW protocol.
- Adds node priority (higher priority = shorter backoff), channel reservation, and detailed action logging.
- Nodes can reserve the channel for the next transmission, and backoff is based on priority.
- Main logic: similar to basic, but with added features for priority and reservation.

### modified/python/modified_macaw.py

- Python version of the modified MACAW protocol.
- Adds node priority, channel reservation, and detailed logs.
- Nodes with higher priority have shorter backoff; can reserve and release the channel.
- Main logic: transmit multiple packets, using reservation if available, with exponential backoff and logging.

---
