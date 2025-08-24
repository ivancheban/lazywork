import pyautogui
import time
import random
import threading
from tkinter import *
from tkinter import ttk
from pystray import MenuItem as item
import pystray
from PIL import Image, ImageDraw
from pynput import keyboard
import schedule
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# --- Global Variables ---
APP_NAME = "LazyWork"
VERSION = "1.0"
automation_thread = None
is_running = False
driver = None

# --- Core Automation Functions ---

def move_mouse_smoothly(x, y, duration):
    """Moves the mouse to a new position with a human-like, non-linear motion."""
    start_x, start_y = pyautogui.position()
    steps = int(duration * 100)
    for i in range(1, steps + 1):
        progress = i / steps
        # Use a non-linear easing function for more natural movement
        ease_progress = progress * (2 - progress)
        current_x = start_x + (x - start_x) * ease_progress
        current_y = start_y + (y - start_y) * ease_progress
        pyautogui.moveTo(current_x, current_y, _pause=False)
        time.sleep(duration / steps)

def random_mouse_movement():
    """Moves the mouse to a random position on the screen."""
    if not is_running:
        return
    screen_width, screen_height = pyautogui.size()
    target_x, target_y = random.randint(0, screen_width), random.randint(0, screen_height)
    move_mouse_smoothly(target_x, target_y, random.uniform(0.5, 1.5))
    print("Moved mouse to:", (target_x, target_y))

def random_keyboard_activity():
    """Types a random character."""
    if not is_running:
        return
    key_to_press = random.choice('abcdefghijklmnopqrstuvwxyz1234567890')
    pyautogui.press(key_to_press)
    print("Pressed key:", key_to_press)


def random_scrolling():
    """Scrolls up or down by a random amount."""
    if not is_running:
        return
    scroll_amount = random.randint(-200, 200)
    pyautogui.scroll(scroll_amount)
    print("Scrolled by:", scroll_amount)


def switch_application():
    """Switches to another application using ALT+TAB."""
    if not is_running:
        return
    pyautogui.hotkey('alt', 'tab')
    print("Switched application.")


def random_mouse_click():
    """Performs a random mouse click."""
    if not is_running:
        return
    pyautogui.click()
    print("Clicked mouse.")


def switch_browser_tab():
    """Switches to a random tab in the Chrome browser."""
    global driver
    if not is_running or not driver:
        return
    try:
        tabs = driver.window_handles
        if len(tabs) > 1:
            current_tab = driver.current_window_handle
            new_tab = random.choice([tab for tab in tabs if tab != current_tab])
            driver.switch_to.window(new_tab)
            print("Switched browser tab.")
    except Exception as e:
        print(f"Error switching browser tab: {e}")


def automation_loop():
    """The main loop for the automation tasks."""
    global is_running
    while is_running:
        actions = [
            random_mouse_movement,
            random_keyboard_activity,
            random_scrolling,
            switch_application,
            random_mouse_click,
            switch_browser_tab,
        ]
        action_to_perform = random.choice(actions)
        action_to_perform()
        time.sleep(random.uniform(2, 5))

# --- GUI and System Tray ---

class Application(Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack()
        self.create_widgets()

    def create_widgets(self):
        self.start_button = ttk.Button(self, text="Start", command=self.start_automation)
        self.start_button.pack(side="left", padx=5, pady=5)

        self.stop_button = ttk.Button(self, text="Stop", command=self.stop_automation, state="disabled")
        self.stop_button.pack(side="left", padx=5, pady=5)

        self.hide_button = ttk.Button(self, text="Hide to Tray", command=self.hide_window)
        self.hide_button.pack(side="left", padx=5, pady=5)


    def start_automation(self):
        global is_running, automation_thread, driver
        if not is_running:
            is_running = True
            self.start_button["state"] = "disabled"
            self.stop_button["state"] = "normal"
            print("Automation started by hotkey or button.")
            try:
                # Configure Chrome options for Selenium
                chrome_options = Options()
                chrome_options.add_experimental_option("detach", True) # Keep browser open
                driver = webdriver.Chrome(options=chrome_options)
                driver.get("https://www.google.com") # Open a starting page
            except Exception as e:
                print(f"Could not start Chrome. Browser features will be disabled. Error: {e}")
                driver = None

            automation_thread = threading.Thread(target=automation_loop)
            automation_thread.start()


    def stop_automation(self):
        global is_running, automation_thread, driver
        if is_running:
            is_running = False
            if automation_thread:
                # We don't join() here to avoid freezing the GUI if the thread is sleeping
                pass
            self.start_button["state"] = "normal"
            self.stop_button["state"] = "disabled"
            if driver:
                try:
                    driver.quit()
                except Exception as e:
                    print(f"Error closing driver: {e}")
                finally:
                    driver = None
            print("Automation stopped by hotkey or button.")

    def hide_window(self):
        self.master.withdraw()
        image = create_image()
        menu = (item('Show', self.show_window, default=True), item('Exit', self.quit_app))
        icon = pystray.Icon(APP_NAME, image, APP_NAME, menu)
        threading.Thread(target=icon.run).start()


    def show_window(self, icon, item):
        icon.stop()
        self.master.deiconify()


    def quit_app(self, icon, item):
        icon.stop()
        self.stop_automation()
        self.master.quit()


def create_image():
    # Create a simple icon for the system tray
    width = 64
    height = 64
    image = Image.new('RGB', (width, height), color = 'black')
    dc = ImageDraw.Draw(image)
    dc.rectangle([width // 2, 0, width, height // 2], fill='white')
    dc.rectangle([0, height // 2, width // 2, height], fill='white')
    return image

# --- Hotkeys (Improved Implementation) ---

def listen_for_hotkeys():
    """Listens for global hotkeys to start and stop the automation."""
    def on_start():
        # Using root.after to ensure the GUI update is thread-safe
        if app:
            root.after(0, app.start_automation)

    def on_stop():
        if app:
            root.after(0, app.stop_automation)

    # Use pynput's built-in HotKey system
    with keyboard.GlobalHotKeys({
        '<ctrl>+<alt>+s': on_start,
        '<ctrl>+<alt>+x': on_stop
    }) as h:
        h.join()


# --- Main Execution ---

if __name__ == "__main__":
    root = Tk()
    root.title(f"{APP_NAME} v{VERSION}")
    app = Application(master=root)

    hotkey_thread = threading.Thread(target=listen_for_hotkeys, daemon=True)
    hotkey_thread.start()

    # --- Scheduling Example ---
    # To use the scheduler, uncomment the following lines and modify as needed.
    # For example, to run the automation every day at 10:30 AM:
    #
    # schedule.every().day.at("10:30").do(app.start_automation)
    # schedule.every().day.at("17:00").do(app.stop_automation)
    #
    # def run_scheduler():
    #     while True:
    #         schedule.run_pending()
    #         time.sleep(1)
    #
    # scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    # scheduler_thread.start()

    root.mainloop()