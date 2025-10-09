import os
import sys
from .tools import mcp


def main() -> None:
    try:
        mcp.run(transport="http")
    except KeyboardInterrupt:
        print("exiting")
        return 0


if __name__ == "__main__":
    main()
