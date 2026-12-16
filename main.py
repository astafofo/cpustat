"""Monitor CPU and memory usage with a live Tkinter graph."""

import tkinter as tk
from tkinter import messagebox, ttk

import psutil


class Monitor:
    def __init__(self, root):
        self.root = root
        self.root.title("cpustat — System pulse")
        self.root.geometry("760x570")
        self.root.minsize(520, 430)
        self.cpu_history = [0.0] * 60
        self.memory_history = [0.0] * 60
        self.after_id = None

        root.configure(bg="#111916")
        outer = tk.Frame(root, bg="#111916", padx=26, pady=22)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="SYSTEM / LIVE", bg="#111916", fg="#92b9a2",
                 font=("Consolas", 9)).pack(anchor="w")
        tk.Label(outer, text="System pulse", bg="#111916", fg="#edf4ec",
                 font=("Segoe UI", 23, "bold")).pack(anchor="w", pady=(4, 17))

        metrics = tk.Frame(outer, bg="#111916")
        metrics.pack(fill="x", pady=(0, 15))
        self.cpu_text = self.metric(metrics, "CPU", 0)
        self.memory_text = self.metric(metrics, "MEMORY", 1)
        settings = tk.Frame(outer, bg="#111916")
        settings.pack(fill="x", pady=(0, 11))
        tk.Label(settings, text="Refresh interval (seconds)", bg="#111916", fg="#9eaaa2",
                 font=("Segoe UI", 9)).pack(side="left")
        self.interval = tk.StringVar(value="1.0")
        ttk.Spinbox(settings, from_=0.5, to=10.0, increment=0.5, width=6,
                    textvariable=self.interval).pack(side="left", padx=10)
        self.status = tk.Label(settings, text="Sampling…", bg="#111916", fg="#92b9a2",
                               font=("Consolas", 9))
        self.status.pack(side="right")

        self.graph = tk.Canvas(outer, bg="#18231e", highlightthickness=0, height=270)
        self.graph.pack(fill="both", expand=True)
        legend = tk.Frame(outer, bg="#111916")
        legend.pack(fill="x", pady=(10, 0))
        tk.Label(legend, text="— CPU", fg="#a6e3bc", bg="#111916",
                 font=("Consolas", 9)).pack(side="left")
        tk.Label(legend, text="— MEMORY", fg="#e1c47e", bg="#111916",
                 font=("Consolas", 9)).pack(side="left", padx=18)
        tk.Label(legend, text="Values are sampled locally; no data is sent.",
                 fg="#718078", bg="#111916", font=("Segoe UI", 8)).pack(side="right")
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.graph.bind("<Configure>", lambda _event: self.draw())
        self.root.after(350, self.update)

    def metric(self, parent, label, column):
        card = tk.Frame(parent, bg="#1a2721", padx=17, pady=13)
        card.grid(row=0, column=column, sticky="ew", padx=(0, 9) if column == 0 else (9, 0))
        parent.columnconfigure(column, weight=1)
        tk.Label(card, text=label, bg="#1a2721", fg="#91a198",
                 font=("Consolas", 9)).pack(anchor="w")
        value = tk.Label(card, text="—", bg="#1a2721", fg="#eef3ed",
                         font=("Segoe UI", 25, "bold"))
        value.pack(anchor="w", pady=(3, 0))
        return value

    def update(self):
        try:
            cpu = psutil.cpu_percent(interval=None)
            memory = psutil.virtual_memory().percent
            self.cpu_history.append(cpu)
            self.memory_history.append(memory)
            self.cpu_history = self.cpu_history[-60:]
            self.memory_history = self.memory_history[-60:]
            self.cpu_text.configure(text=f"{cpu:.1f}%")
            self.memory_text.configure(text=f"{memory:.1f}%")
            self.status.configure(text="LIVE")
            self.draw()
        except psutil.Error as error:
            self.status.configure(text=f"Sampling error: {error}")
        try:
            seconds = float(self.interval.get())
            if not 0.5 <= seconds <= 10:
                raise ValueError
        except ValueError:
            self.status.configure(text="Interval must be 0.5–10 seconds")
            seconds = 1.0
        self.after_id = self.root.after(max(500, int(seconds * 1000)), self.update)

    def draw(self):
        canvas = self.graph
        canvas.delete("all")
        width, height = canvas.winfo_width(), canvas.winfo_height()
        if width < 40 or height < 40:
            return
        left, right, top, bottom = 38, width - 16, 16, height - 23
        for percent in (0, 25, 50, 75, 100):
            y = bottom - (bottom - top) * percent / 100
            canvas.create_line(left, y, right, y, fill="#293831")
            canvas.create_text(left - 8, y, text=str(percent), fill="#708078",
                               font=("Consolas", 8), anchor="e")
        for values, color in ((self.cpu_history, "#a6e3bc"), (self.memory_history, "#e1c47e")):
            points = []
            for index, value in enumerate(values):
                x = left + (right - left) * index / max(1, len(values) - 1)
                y = bottom - (bottom - top) * min(100, max(0, value)) / 100
                points.extend((x, y))
            if len(points) >= 4:
                canvas.create_line(*points, fill=color, width=2, smooth=True)

    def close(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
        self.root.destroy()


def main():
    try:
        root = tk.Tk()
        Monitor(root)
        root.mainloop()
    except tk.TclError as error:
        messagebox.showerror("cpustat", str(error))


if __name__ == "__main__":
    main()
