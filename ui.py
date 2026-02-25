import tkinter as tk
from PIL import Image, ImageTk
import cv2
import time
from gestures import HandGestureController
from file_manager import FileManager

def start_ui(controller):
    global root, video_label, cap
    root = tk.Tk()
    root.title("Tataco AI Viewer")

    cap = cv2.VideoCapture(0)

    fm = FileManager()
    try:
        fm.open_pdf("example.pdf")
    except FileNotFoundError:
        print("ملف example.pdf ما كاينش، دير واحد PDF في نفس المجلد!")

    video_label = tk.Label(root)
    video_label.pack()

    page_label = tk.Label(root)
    page_label.pack()

    current_page = 0
    last_action_time = 0   
    action_delay = 0.9     

    def update_frame():
        nonlocal current_page, last_action_time
        ret, frame = cap.read()
        if not ret:
            root.after(10, update_frame)
            return

        frame, action, zoom = controller.process_frame(frame)

        now = time.time()
        if action and (now - last_action_time > action_delay):
            if action == 'up' or action == 'prev_page':
                current_page = max(0, current_page - 1)
            elif action == 'down' or action == 'next_page':
                current_page = min(fm.page_count - 1, current_page + 1)
            last_action_time = now

        try:
            img = fm.get_page(current_page)
            w, h = img.size
            img = img.resize((int(w * zoom), int(h * zoom)))
        except:
            img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        imgtk = ImageTk.PhotoImage(img)
        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)

        page_label.configure(text=f"صفحة {current_page + 1} / {fm.page_count}")

        root.after(10, update_frame)

    update_frame()
    root.mainloop()