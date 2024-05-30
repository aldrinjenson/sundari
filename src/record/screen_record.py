
import datetime
import os
import threading
import time
import json
from PIL import ImageGrab
from imagehash import average_hash
from src.vision import describe_image
from datetime import datetime
from utils.general import get_active_window_info


document_queue = []
prev_image = None

EXCLUDED_APPS = ["slack", "zoom", "microsoft teams", "whatsapp", "telegram"]
NEW_SCREENSHOT_FOLDER_NAME = "screenshots"


def take_screenshot():
    global document_queue, prev_image
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    app_name, window_title = get_active_window_info()
    full_window_name = f"{app_name} {window_title}"

    if any(app.lower() in full_window_name.lower() for app in EXCLUDED_APPS):
        print("excluded app. not taking ss")
        return

    screenshot = ImageGrab.grab()
    width, height = screenshot.size
    crop_coordinates = (1500, 165, width, height - 290)
    cropped_image = screenshot.crop(crop_coordinates)
    screenshot = cropped_image

    new_image_name = f"{timestamp}.png"
    full_image_name = f"{NEW_SCREENSHOT_FOLDER_NAME}/{new_image_name}"

    screenshot.save(full_image_name)
    if prev_image:
        diff = average_hash(screenshot) - average_hash(prev_image)
        print("diff = ", diff)
        cutoff = 0.5
        if diff < cutoff:
            print("images are similar")
            return None
        print("images are not similar")
    prev_image = screenshot
    return full_image_name


def save_image_description(image_path=""):
    description = describe_image(image_path=image_path)
    file_path = "screenshot_descriptions.json"
    with open(file_path, "r") as file:
        existing_data = json.load(file)
    new_description = {
        "description": description,
        "time_taken": str(datetime.now()),
    }
    existing_data.append(new_description)
    with open(file_path, "w") as file:
        json.dump(existing_data, file, indent=4)


def capture_screenshots_periodically(interval_seconds):
    while True:
        try:
            screenshot_path = take_screenshot()
            if screenshot_path:
                save_image_description(screenshot_path)
            time.sleep(interval_seconds)
        except Exception as e:
            print(f"An error occurred: {e}")


def start_screenshot_thread(interval_seconds):

    if not os.path.exists(NEW_SCREENSHOT_FOLDER_NAME):
        print("creating new screenshot folder")
        os.makedirs(NEW_SCREENSHOT_FOLDER_NAME)
    thread = threading.Thread(
        target=capture_screenshots_periodically, args=(interval_seconds,)
    )
    thread.daemon = True
    thread.start()
    print("started screenshot thread")

# start_screenshot_thread(2)

# def main():
#     start_screenshot_thread(2)
#     while True:
#         print("running")
#         time.sleep(5)
        
# main()