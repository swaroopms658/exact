
import shutil
import os

# Files/Folders to include
folders = [
    "Task1", "Task2", "Task3", "Task4", "Task5", "Task6", "Task7_AllInOne",
    "OPC_UA_Assignment"
]
files = ["README.md"]

# Create a temporary directory to structure the zip
base_dir = "Assignment_Submission"
if os.path.exists(base_dir):
    shutil.rmtree(base_dir)
os.makedirs(base_dir)

for folder in folders:
    # Ignore node_modules, .git, etc
    shutil.copytree(folder, os.path.join(base_dir, folder), ignore=shutil.ignore_patterns('node_modules', '*.pyc', '__pycache__', '.git', 'logs'))
    # Also add logs if "Sample Output" is requested, but instructions say "Sample Output: At least 2 hourly sheets."
    # So I should copy the logs folder for OPC_UA_Assignment manually if needed?
    # shutil.copytree ignores 'logs' above. Let's handle logs separately if we want to include sample logs.
    # The requirement says "Sample Output". I'll create a "Sample_Output" folder inside the zip.

# Copy README
shutil.copy("README.md", base_dir)

# Create Sample Output folder
sample_output_dir = os.path.join(base_dir, "Sample_Output")
os.makedirs(sample_output_dir)

# Copy existing logs to Sample Output
log_source = "OPC_UA_Assignment/logs"
if os.path.exists(log_source):
    for f in os.listdir(log_source):
        if f.endswith(".csv"):
            shutil.copy(os.path.join(log_source, f), sample_output_dir)

# Zip it
shutil.make_archive("Data_Integration_Assignment_Submission", 'zip', base_dir)

# Clean up temp dir
shutil.rmtree(base_dir)

print("Created Data_Integration_Assignment_Submission.zip")
