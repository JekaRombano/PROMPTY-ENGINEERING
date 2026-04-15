from Main import*
from ENVI import*
import os


def envi_exists():
    """Check if the .evi file exists in the current directory."""
    return os.path.exists(".env")

# Example usage:
if envi_exists():
    launch()
else:
    main()