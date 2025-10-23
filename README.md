# mini-workflow

## How to Run

Follow these steps to run the `mini-workflow` project:

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/NguyenQuocTien240103/mini-workflow.git
   cd mini-workflow
   ```

2. **Prepare the Environment**:
   Ensure Python is installed on your system. Verify by running:
   ```bash
   python --version
   ```

3. **Check Dependencies**:
   This project does not require any external libraries. It uses Python's built-in `csv` and `json` modules.

4. **Prepare the Input File**:
   Ensure the `emails.csv` file exists in the same directory as `main.py` and contains the following columns:
   - `id`
   - `sender`
   - `subject`
   - `body`

5. **Run the Script**:
   Execute the script by running:
   ```bash
   python main.py
   ```

6. **Check the Output**:
   - The script generates a `leave_request.json` file in the same directory.
   - It also prints the filtered data to the console for verification.