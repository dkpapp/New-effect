from playwright.sync_api import sync_playwright

def capture_section():
    with sync_playwright() as p:
        # Launch browser in headless mode
        browser = p.chromium.launch(headless=True)
        
        # Set viewport and device_scale_factor=2 for high-resolution (Retina) quality
        context = browser.new_context(
            viewport={'width': 1080, 'height': 1920},
            device_scale_factor=2 
        )
        page = context.new_page()

        url = "https://github.com/Asabeneh/30-Days-Of-Python/blob/master/14_Day_Higher_order_functions/14_higher_order_functions.md"
        print("Navigating to the GitHub page...")
        page.goto(url, timeout=60000)

        # Wait for the markdown content to load fully
        page.wait_for_selector(".markdown-body")
        print("Calculating exact coordinates for cropping...")

        # Locate the starting header ("Day 14") and ending header ("Exercises")
        start_locator = page.locator('h1:has-text("Day 14"), h2:has-text("Day 14")').first
        end_locator = page.locator('h2:has-text("Exercises: Day 14")').first

        start_box = start_locator.bounding_box()
        end_box = end_locator.bounding_box()

        if start_box and end_box:
            # Get the container bounding box to maintain proper width margins
            container = page.locator(".markdown-body")
            container_box = container.bounding_box()

            # Calculate the clipping region
            # Y-Start: Just below the "Day 14" heading
            y_start = start_box["y"] + start_box["height"] + 20
            # Y-End: Just above the "Exercises" heading
            y_end = end_box["y"] - 20 
            
            clip_region = {
                "x": container_box["x"] - 20, 
                "y": y_start,
                "width": container_box["width"] + 40,
                "height": y_end - y_start
            }

            print("Capturing the high-quality screenshot...")
            page.screenshot(
                path="High_Quality_Python_Notes.png", 
                clip=clip_region, 
                full_page=True
            )
            print("Success! Saved as 'High_Quality_Python_Notes.png'")
        else:
            print("Error: Could not find the specified headings on the page.")

        browser.close()

if __name__ == "__main__":
    capture_section()

