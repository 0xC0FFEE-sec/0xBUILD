import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

# Add your servers here. Each entry maps a friendly name
# to SSH credentials loaded from environment variables.
# "mount" is optional — set it to the mount point of an external disk.
SERVERS = {
    "server-1": {
        "host": os.getenv("SERVER1_HOST"),
        "user": os.getenv("SERVER1_USER"),
        "password": os.getenv("SERVER1_PASS"),
        "mount": "/mnt/external-disk"
    },
    "server-2": {
        "host": os.getenv("SERVER2_HOST"),
        "user": os.getenv("SERVER2_USER"),
        "password": os.getenv("SERVER2_PASS")
    },
}
