"""Run a PHP snippet through the temporary helper on the authorized SQ9 lab."""

import base64
import pathlib
import sys

import requests


host, source = sys.argv[1:3]
snippet = pathlib.Path(source).read_bytes()
response = requests.post(
    f"http://{host}/pb_exec.php",
    data={"c": base64.b64encode(snippet).decode()},
    timeout=15,
)
print("HTTP", response.status_code)
print(response.text[:20000])
