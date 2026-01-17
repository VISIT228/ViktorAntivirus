# ~/Documents/ViktorAntivirus/brain/engine.py
# ~/Documents/ViktorAntivirus/brain/engine.py
import hashlib
import os
import shutil

class AntivirusEngine:
    def __init__(self):
        self.quarantine_path = os.path.expanduser("~/Documents/ViktorAntivirus/quarantine/")
        self.signatures = ["69630e4574ec6798239b091cda43dca0"] 
        
        if not os.path.exists(self.quarantine_path):
            os.makedirs(self.quarantine_path)

    def scan_file(self, file_path):
        file_hash = self.get_file_hash(file_path)
        print(f"[DEBUG]: Сканування {file_path} | Хеш: {file_hash}") # ДОДАЙТЕ ЦЕ
        
        if file_hash in self.signatures:
            self.move_to_quarantine(file_path)
            return True
        return False

    def get_file_hash(self, file_path):
        hasher = hashlib.md5()
        try:
            with open(file_path, 'rb') as f:
                buf = f.read()
                hasher.update(buf)
            return hasher.hexdigest()
        except Exception as e:
            print(f"[ПОМИЛКА ЧИТАННЯ]: {e}")
            return None

    def move_to_quarantine(self, file_path):
        try:
            filename = os.path.basename(file_path)
            dest = os.path.join(self.quarantine_path, filename)
            shutil.move(file_path, dest)
            os.chmod(dest, 0o000)
            print(f"!!! ЗАГРОЗА ІЗОЛЬОВАНА: {filename} !!!")
        except Exception as e:
            print(f"[ПОМИЛКА КАРАНТИНУ]: {e}")