"""Central configuration. Secrets come from environment variables / .env file."""
import os
import sys
import shutil

# Folder of the program (exe folder when packaged) and a ALWAYS-WRITABLE data folder.
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
    DATA_DIR = os.path.join(os.getenv("LOCALAPPDATA", BASE_DIR), "SecureBankAI")
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = BASE_DIR
os.makedirs(DATA_DIR, exist_ok=True)

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(DATA_DIR, ".env"))
    load_dotenv(os.path.join(BASE_DIR, ".env"))
except ImportError:
    pass


def resource_path(name):
    """Path of a bundled resource (icon) both in development and inside the .exe."""
    base = getattr(sys, "_MEIPASS", BASE_DIR)
    return os.path.join(base, name)

LOCAL_DATA_DIR = os.path.join(
    os.environ.get("LOCALAPPDATA", os.path.expanduser("~")),
    "SecureBankAI"
)

os.makedirs(LOCAL_DATA_DIR, exist_ok=True)

DB_PATH = os.path.join(LOCAL_DATA_DIR, "securebank.db")
# First packaged launch: initialise the writable user-data database from the
# adjacent deployment database when the installer/build folder supplies one.
if getattr(sys, "frozen", False) and not os.path.exists(DB_PATH):
    packaged_db = os.path.join(BASE_DIR, "securebank.db")
    if os.path.isfile(packaged_db):
        shutil.copy2(packaged_db, DB_PATH)

# Privileged-role registration is disabled until the administrator configures unique codes.
STAFF_CODE = os.getenv("SB_STAFF_CODE", "").strip()
ADMIN_CODE = os.getenv("SB_ADMIN_CODE", "").strip()

SMTP_USER = os.getenv("SB_SMTP_USER", "")
SMTP_APP_PASSWORD = os.getenv("SB_SMTP_APP_PASSWORD", "")
SECURITY_TEAM_EMAIL = os.getenv("SB_SECURITY_EMAIL", SMTP_USER)

MEDIUM_RISK = 40          # risk score thresholds (0-100)
HIGH_RISK = 70
LOCKOUT_FAILS = 5         # consecutive failures before temporary lock
LOCKOUT_SECONDS = 120
IDLE_TIMEOUT = 300        # seconds of inactivity before automatic logout


def email_configured():
    return bool(SMTP_USER and SMTP_APP_PASSWORD)

