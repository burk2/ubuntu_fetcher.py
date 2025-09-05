import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image(url):
    try:
        # Make the request
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # Check content type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠️ Skipping {url} (not an image).")
            return

        # Create directory if not exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Extract filename from URL or generate unique one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename, generate one
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠️ Skipping duplicate: {filename}")
            return

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved as: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")


def main():
    # Predefined car image URLs 
    urls = [
        "https://upload.wikimedia.org/wikipedia/commons/3/3e/Tesla_Model_3_parked%2C_front_driver_side.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/1/1e/2018_BMW_M5_front_6.26.18.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/0/05/2019_Toyota_Camry_LE_front_6.8.19.jpg"
    ]

    print("🌍 Fetching car images from the web...")
    for url in urls:
        fetch_image(url)


if __name__ == "__main__":
    main()
