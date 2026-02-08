# OPC UA Assignment Instructions

## Setup

1. **Install Python**: Ensure Python 3.7+ is installed.
2. **Install Dependencies**:
   Open a terminal in this directory and run:
   ```bash
   pip install asyncua pandas openpyxl
   ```

## Running the Simulation

This assignment consists of a Server (Simulator) and a Client (Logger).

### Step 1: Start the Server
The server simulates 10 tags updating every second.
1. Open a terminal.
2. Run:
   ```bash
   python server.py
   ```
3. You should see "Starting Server!" and log messages.

### Step 2: Start the Client
The client connects to the server and logs data every minute.
1. Open a new terminal.
2. Run:
   ```bash
   python client.py
   ```
3. It will connect to `opc.tcp://localhost:4840/freeopcua/server/`.
4. Data will be logged to the `logs` directory in CSV format.
5. A new file is created for every hour (e.g., `OPC_Log_2025-08-08_12.csv`).

## Deliverables Checklist
- [x] Source Code (server.py, client.py)
- [ ] Resume (Please add your PDF)
- [x] Instructions File (This file)
- [ ] Sample Output (Run the client for a few minutes to generate logs in `logs/`)
- [ ] GitHub Link (Upload to your repository)
