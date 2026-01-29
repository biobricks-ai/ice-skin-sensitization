import requests
import os

url = "https://ice.ntp.niehs.nih.gov/downloads/casreferencelists/OECD%20Defined%20Approach%20to%20Skin%20Sensitization%20LLNA%20(R).xlsx"
output_path = "download/source.xlsx"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

response = requests.get(url, verify=False) # Skip SSL verification if needed, common with some gov sites or redirect issues
response.raise_for_status()

with open(output_path, "wb") as f:
    f.write(response.content)

print(f"Downloaded {url} to {output_path}")
