import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import cv2
import threading
import time

from config import settings
from src.camera import Camera
from src.filters import FilterManager
from src.layout import LayoutManager


class PhotoBoothUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Photobooth")

        self.camera = Camera(
            width=settings.CAMERA_WIDTH,
            height=settings.CAMERA_HEIGHT
        )

        self.current_filter = tk.StringVar(value="None")
        self.current_layout = tk.StringVar(value="2x2")
        self.captured_images = []

        self._setup_ui()
        self._start_camera()

    def _setup_ui(self):
        self.preview_label = tk.Label(self.root)
        self.preview_label.pack()

        controls = tk.Frame(self.root)
        controls.pack(pady=10)

        ttk.Label(controls, text="Filter").grid(row=0, column=0)
        ttk.Combobox(
            controls,
            textvariable=self.current_filter,
            values=["None", "grayscale", "sepia", "vintage", "soft_blur"],
            state="readonly"
        ).grid(row=0, column=1)

        ttk.Label(controls, text="Layout").grid(row=0, column=2)
        ttk.Combobox(
            controls,
            textvariable=self.current_layout,
            values=["2x2", "3x1"],
            state="readonly"
        ).grid(row=0, column=3)

        ttk.Button(
            controls,
            text="Start",
            command=self.start_session
        ).grid(row=0, column=4, padx=10)

        self.countdown_label = tk.Label(
            self.root, font=("Arial", 48), fg="red"
        )
        self.countdown_label.pack()

    def _start_camera(self):
        try:
            self.camera.open()
        except Exception as e:
            messagebox.showerror("Camera Error", str(e))
            self.root.destroy()
            return

        self._update_preview()

    def _update_preview(self):
        frame = self.camera.read()
        frame = FilterManager.apply(frame, self.current_filter.get())

        if len(frame.shape) == 2:
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
        else:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(frame)
        imgtk = ImageTk.PhotoImage(image=img)

        self.preview_label.imgtk = imgtk
        self.preview_label.configure(image=imgtk)

        self.root.after(30, self._update_preview)

    def start_session(self):
        self.captured_images.clear()
        threading.Thread(target=self._capture_sequence, daemon=True).start()

    def _capture_sequence(self):
        for _ in range(settings.PHOTOS_PER_SESSION):
            for i in range(settings.COUNTDOWN_SECONDS, 0, -1):
                self.countdown_label.config(text=str(i))
                time.sleep(1)

            self.countdown_label.config(text="")
            frame = self.camera.read()
            frame = FilterManager.apply(frame, self.current_filter.get())
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            self.captured_images.append(Image.fromarray(frame))

        self._finalize_photo()

    def _finalize_photo(self):
        if self.current_layout.get() == "2x2":
            final = LayoutManager.layout_2x2(self.captured_images)
        elif self.current_layout.get() == "1x4":
            final = LayoutManager.layout_1x4(self.captured_images)
        
        elif self.current_layout.get() == "1x3":
            final = LayoutManager.layout_1x3(self.captured_images)
        

        output_path = settings.OUTPUT_DIR / f"photo_{int(time.time())}.jpg"
        final.save(output_path)

        messagebox.showinfo("Done", f"Ảnh đã lưu:\n{output_path}")
