import ssl
import urllib.request
import urllib.error

context = ssl.create_default_context()
context.minimum_version = ssl.TLSVersion.TLSv1_2

url = "https://example.com"

try:
    with urllib.request.urlopen(
        url, context=context, timeout=10
    ) as response:
        print(f"HTTP status:{response.status}")
        print(response.read(200).decode(
            "utf-8", errors="replace"
        ))
except urllib.error.URLError as exc:
    print(f"Connection failed:{exc.reason}")
    raise SystemExit(1)
