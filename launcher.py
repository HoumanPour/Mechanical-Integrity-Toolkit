import sys
from pathlib import Path
import streamlit.web.cli as stcli

if __name__ == "__main__":
    app_path = Path(__file__).resolve().with_name("app.py")

    sys.argv = [
        "streamlit",
        "run",
        str(app_path),
        "--global.developmentMode=false",
        "--server.address=127.0.0.1",
        "--server.headless=false"
    ]

    sys.exit(stcli.main())