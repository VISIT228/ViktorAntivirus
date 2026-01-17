import sys
import os
import threading

# Додаємо шлях до модулів, щоб Python їх бачив
base_path = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_path)

try:
    from ui.app_window import AntivirusUI
    from brain.engine import AntivirusEngine
    from scanner.monitor import RealTimeMonitor
except ImportError as e:
    print(f"Помилка імпорту: {e}. Перевірте наявність файлів у папках brain, ui, scanner")
    sys.exit(1)

class MainController:
    def __init__(self):
        try:
            self.engine = AntivirusEngine()
            self.monitor = RealTimeMonitor(self.engine.scan_file)
            # Передаємо метод toggle_system в UI
            self.ui = AntivirusUI(self.toggle_system)
            self.is_active = False
        except Exception as e:
            print(f"Критична помилка ініціалізації: {e}")

    def toggle_system(self):
        if not self.is_active:
            self.is_active = True
            # Запускаємо монітор у фоновому потоці, щоб вікно не замерзло
            self.monitor_thread = threading.Thread(target=self.monitor.start, daemon=True)
            self.monitor_thread.start()
            self.ui.update_status(True)
            self.ui.add_log("СИСТЕМА: ЗАПУЩЕНО")
        else:
            self.is_active = False
            self.monitor.stop()
            self.ui.update_status(False)
            self.ui.add_log("СИСТЕМА: ЗУПИНЕНО")

    def run(self):
        print("Запуск графічного інтерфейсу...")
        self.ui.run()

if __name__ == "__main__":
    controller = MainController()
    controller.run()