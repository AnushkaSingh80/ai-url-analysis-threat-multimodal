from playwright.sync_api import sync_playwright
import time
import random

# Read websites from file
with open("new_websites.txt", "r") as file:
    websites = [line.strip() for line in file.readlines() if line.strip()]

print(f"Total websites loaded: {len(websites)}")

with sync_playwright() as p:

    # Launch browser
    browser = p.chromium.launch(
        headless=False
    )

    # Loop through websites
    for site in websites:

        page = browser.new_page(
    viewport={"width": 1440, "height": 2200}
)

        try:
            print(f"\nOpening: {site}")

            # Open website
            page.goto(
                site,
                timeout=60000,
                wait_until="domcontentloaded"
            )

            # Wait for page to visually load
            page.wait_for_timeout(12000)

           # Small human-like delay
            wait_time = random.randint(5,8)
            time.sleep(wait_time)

            # Mouse movement
            page.mouse.move(
                random.randint(100, 500),
                random.randint(100, 500)
            )

            # Create filename
            filename = (
                site.replace("https://", "")
                .replace("http://", "")
                .replace("/", "")
                + ".png"
            )

            # Take screenshot
            page.screenshot(
                path=f"screenshots/{filename}",
                full_page=True
            )

            print(f"Saved: {filename}")

        except Exception as e:
            print(f"Failed: {site}")
            print(e)

        finally:
            page.close()

    browser.close()

print("\nCrawling Finished!")