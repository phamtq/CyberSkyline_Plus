# Name: Timothy Pham
# Date: 12-11-2026
# Version: v1.0.0
#
# Purpose: To decode this custom file format that contains a log of a service
# and produce output (a file) that Linux command line tools can work on to 
# produce the answer for the challenges.
# TODO Remove
import pdb
import datetime

def convertToInt(content: str) -> int:
    return int(content, 16)

def convertToASCII(content: str) -> None:
    pass


# Open file in read only mode
file = open("raw.hex_output.txt", "r")

# Header output
# - Magic Bytes
fileCheck = file.read(16)

# Check if this is a valid log file
if fileCheck != "91534b590d0a1a0a":
    print("This isn't a custom log file for the challenge!\n")
    file.close()
    exit()

# - Version
version = file.read(2)
versionConverted = convertToInt(version)
print(f"Version: v{versionConverted}")

# - Creation Timestamp
createTimestamp = file.read(16)
timestampConverted = convertToInt(createTimestamp)



print(datetime.datetime.fromtimestamp(int(timestampConverted))
      .strftime('%Y-%m-%d %H:%M:%S'))

# Close the file
file.close()
