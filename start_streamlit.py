"""Start Streamlit server."""
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

# Change to project directory
project_dir = Path(__file__).parent
print(f"Starting Streamlit from: {project_dir}")

# Start Streamlit in background
cmd = [
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "run_streamlit.py",
    "--server.port=8501",
    "--server.headless=true"
]

print(f"\nStarting Streamlit server...")
print(f"Command: {' '.join(cmd)}\n")

process = subprocess.Popen(
    cmd,
    cwd=project_dir,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1
)

# Wait for server to start and capture output
print("Server output:")
print("=" * 80)

url_found = False
for i in range(50):  # Wait up to 50 lines or until URL found
    line = process.stdout.readline()
    if not line:
        break
    print(line.rstrip())
    
    # Look for the URL in output
    if "Local URL:" in line or "localhost" in line.lower():
        url_found = True
    if "Network URL:" in line:
        break

print("=" * 80)

if url_found:
    print("\n✅ Streamlit server started successfully!")
    print("\n🌐 Access the app at:")
    print("   Local:   http://localhost:8501")
    print("   Network: http://127.0.0.1:8501")
    print("\n📝 To stop the server:")
    print(f"   Process ID: {process.pid}")
    print(f"   Command: taskkill /PID {process.pid} /F")
    print("\n⏸️  Server is running in background...")
    print("   (This script will exit, but server continues)")
else:
    print("\n⚠️  Could not confirm server started.")
    print(f"   Check if process {process.pid} is running")
    print("   Try accessing http://localhost:8501 manually")

# Keep process running but don't wait for it
time.sleep(2)
print("\n✅ Script complete - Streamlit running in background")
