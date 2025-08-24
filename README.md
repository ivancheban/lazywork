# LazyWork Clone - Automation & Presence Simulator

This Python script is a desktop application designed to simulate user activity on a computer. It mimics human-like interactions such as mouse movements, keyboard typing, scrolling, and application switching. It is intended for personal use in situations where maintaining an active session is necessary.

The application provides a simple graphical user interface (GUI), can be hidden to the system tray, and controlled via global keyboard shortcuts.

## Features

*   **Random Human-Like Cursor Movements**: Simulates smooth, non-linear mouse movements to random positions on the screen.
*   **Keyboard Activity**: Injects random, non-conflicting keypress events.
*   **Scrolling Events**: Performs both vertical and horizontal scrolling.
*   **Application Switching**: Simulates `ALT+TAB` to switch between focused application windows.
*   **Browser Tab Changing**: Actively switches between tabs in Google Chrome using Selenium.
*   **Mouse Clicking**: Performs random mouse clicks.
*   **GUI Control Panel**: Easy-to-use interface to start, stop, and hide the application.
*   **Hidden / Tray Mode**: The application can be hidden from the taskbar and run discreetly in the system tray.
*   **Global Hotkeys**:
    *   `Ctrl + Alt + S`: Start the automation.
    *   `Ctrl + Alt + X`: Stop the automation.
*   **Scheduled Run (Optional)**: The script includes a commented-out section to schedule start and stop times automatically.

## Prerequisites

Before you run this script, you must have the following installed:

1.  **Python 3**: Make sure Python 3 is installed.
2.  **Google Chrome**: The browser automation features are built for Google Chrome.
3.  **ChromeDriver**: You must download the version of ChromeDriver that corresponds to your installed version of Google Chrome.
    *   Download from the official site: [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)
    *   Place the `chromedriver.exe` (or `chromedriver` on macOS/Linux) executable in the **same directory** as the Python script.

## Installation

1.  **Download the Script**: Save the Python script to a file, for example, `lazywork_clone.py`.

2.  **Install Required Libraries**: Open a terminal or command prompt and run the following command to install all the necessary Python packages:
    ```bash
    pip install pyautogui Pillow pystray pynput schedule selenium
    ```

## How to Use

1.  **Run the Script**: Navigate to the directory where you saved the script and run it from your terminal:
    ```bash
    python lazywork_clone.py
    ```

2.  **Using the GUI**:
    *   **Start**: Begins the automation simulation. The "Stop" button will become active.
    *   **Stop**: Halts the automation. The "Start" button will become active.
    *   **Hide to Tray**: Hides the main window. An icon will appear in your system tray.

3.  **Using the System Tray Icon**:
    *   Right-click the tray icon to see the menu.
    *   **Show**: Restores the main application window.
    *   **Exit**: Stops the automation and closes the application completely.

4.  **Using Hotkeys**:
    *   Press `Ctrl + Alt + S` at any time to start the automation.
    *   Press `Ctrl + Alt + X` at any time to stop the automation.

## Enabling the Scheduler (Optional)

If you want the script to start and stop automatically at specific times, you can enable the scheduler.

1.  Open the script file (`lazywork_clone.py`) in a text editor.
2.  Scroll down to the `if __name__ == "__main__":` block at the end of the file.
3.  Uncomment the "Scheduling Example" section (remove # at the beginning of each line).
4.  Modify the times in `schedule.every().day.at("HH:MM")` to your desired start and stop times. For example:
    ```python
    # Start at 9:00 AM and stop at 5:00 PM
    schedule.every().day.at("09:00").do(app.start_automation)
    schedule.every().day.at("17:00").do(app.stop_automation)
    ```
5.  Save the file and run it. The automation will now trigger based on your schedule.

## Disclaimer

This tool is intended for personal use only. The user assumes all responsibility for their actions. Always use automation tools ethically and responsibly.
