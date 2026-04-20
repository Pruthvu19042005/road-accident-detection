import cv2
import numpy as np
import os
import winsound
import threading
import time
import tkinter as tk
from PIL import Image, ImageTk

alarm_triggered = False
font = cv2.FONT_HERSHEY_SIMPLEX


# 📸 Save accident photo
def save_accident_photo(frame):
    try:
        current_date_time = time.strftime("%Y-%m-%d-%H%M%S")
        directory = "accident_photos"
        if not os.path.exists(directory):
            os.makedirs(directory)
        filename = f"{directory}/{current_date_time}.jpg"
        cv2.imwrite(filename, frame)
        print(f"Accident photo saved as {filename}")
    except Exception as e:
        print(f"Error saving accident photo: {e}")


# 🚑 Dummy ambulance call (no Twilio)
def call_ambulance():
    print("🚑 Ambulance call triggered (Demo)")


# 🚨 Alert popup
def show_alert_message():
    def on_call_ambulance():
        call_ambulance()
        alert_window.destroy()

    # Beep sound
    winsound.Beep(2500, 1500)

    alert_window = tk.Tk()
    alert_window.title("Accident Alert")
    alert_window.geometry("400x200")

    label = tk.Label(
        alert_window,
        text="🚨 Accident Detected!\n\nIs it Critical?",
        font=("Helvetica", 14),
        fg="red"
    )
    label.pack(pady=10)

    btn_call = tk.Button(alert_window, text="Call Ambulance", command=on_call_ambulance)
    btn_call.pack(pady=5)

    btn_cancel = tk.Button(alert_window, text="Cancel", command=alert_window.destroy)
    btn_cancel.pack(pady=5)

    alert_window.mainloop()


# 🔁 Thread for alert
def start_alert_thread():
    thread = threading.Thread(target=show_alert_message)
    thread.daemon = True
    thread.start()


# ▶️ Main application
def startapplication():
    global alarm_triggered

    video = cv2.VideoCapture("test_video.mp4")

    frame_count = 0  # for demo trigger

    while True:
        ret, frame = video.read()
        if not ret:
            print("Video ended")
            break

        frame_count += 1

        # 🎯 DEMO: trigger accident after 100 frames
        if frame_count == 100 and not alarm_triggered:
            save_accident_photo(frame)
            alarm_triggered = True
            start_alert_thread()

        # 🖥 Display text if triggered
        if alarm_triggered:
            cv2.rectangle(frame, (0, 0), (350, 50), (0, 0, 0), -1)
            cv2.putText(
                frame,
                "Accident Detected (Demo)",
                (20, 30),
                font,
                0.8,
                (0, 255, 255),
                2
            )

        cv2.imshow("Accident Detection System", frame)

        if cv2.waitKey(30) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()


# ▶️ Run
if __name__ == "__main__":
    startapplication()