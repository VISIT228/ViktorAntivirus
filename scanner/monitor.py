# ~/Documents/ViktorAntivirus/scanner/monitor.py
import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ScanHandler(FileSystemEventHandler):
    def __init__(self, engine_callback):
        self.engine_callback = engine_callback

    def on_created(self, event):
        if not event.is_directory:
            print(f"[DEBUG]: Файл виявлено: {event.src_path}")
            time.sleep(0.5)
            self.engine_callback(event.src_path)

class RealTimeMonitor:
    def __init__(self, engine_callback):
        self.engine_callback = engine_callback
        self.observer = None # Поки що порожньо
        self.watch_path = os.path.expanduser("~/Downloads")

    def start(self):
        # Щоразу створюємо НОВИЙ об'єкт Observer
        self.observer = Observer()
        handler = ScanHandler(self.engine_callback)
        self.observer.schedule(handler, self.watch_path, recursive=False)
        self.observer.start()
        print(f"[МОНІТОР]: Спостереження за {self.watch_path} активовано.")

    def stop(self):
        if self.observer:
            self.observer.stop()
            self.observer.join()
            print("[МОНІТОР]: Спостереження зупинено.")