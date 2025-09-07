import os
import requests

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the URL of the image: ")

    # Create directory if it doesn’t exist
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Fetch the image from the web
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # raise error for bad status codes

        # Extract filename from URL
        filename = url.split("/")[-1]
        if not filename:  # if no filename in URL, generate one
            filename = "downloaded_image.jpg"

        filepath = os.path.join(folder, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved successfully at {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please enter a valid image link.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Please check your internet.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
