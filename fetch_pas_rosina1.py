# Script for fetching data from rosina1
# import subprocess
# subprocess.run(["scp", "temp_data", "solar@rosina1:/DATA/SOLAR/DATA/L1/20260204/solo_L1_swa-pas-mom_20260204_V01.cdf"])

import subprocess

def copy_data():
    # Use the alias name from your .ssh/config
    # This automatically inherits the ProxyJump and other settings
    alias = "rosina1"
    remote_path = "/DATA/SOLAR/DATA/L2/20260118/solo_L2_swa-pas-vdf_20260118_V02.cdf"
    local_path = "data"

    command = [
        "scp",
        "-o", "HostKeyAlgorithms=+ssh-rsa",
        "-o", "PubkeyAcceptedAlgorithms=+ssh-rsa",
        "-o", "KexAlgorithms=+diffie-hellman-group1-sha1", # For very old servers
        f"{alias}:{remote_path}",
        local_path
    ]

    try:
        # We use shell=False for security, passing the list directly
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print("File copied successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error occurred:\n{e.stderr}")
        # If it fails, e.stderr will now be very detailed because of the -v flag

copy_data()