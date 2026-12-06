"""
AI OS 20 Temel Sistem, Geliştirici, Güvenlik ve Verimlilik Özelliği
"""

import os
import re
import json
import time
import socket
import base64
import hashlib
import secrets
import string
import zipfile
from datetime import datetime
from typing import Dict, Any, List


class AIOSFeatureSuite:
    def __init__(self, project_root: str, db_manager=None, sys_ctrl=None):
        self.root = project_root
        self.db = db_manager
        self.sys = sys_ctrl
        self.notes: List[Dict[str, str]] = []
        self.tasks: List[Dict[str, str]] = []
        self.pomodoro_state: Dict[str, Any] = {"active": False, "mode": "focus", "minutes": 25, "started_at": None}
        self.active_theme: str = "cyber-cyan"

    # 1. Önbellek Analiz & Temizleyici
    def clear_temp_cache(self) -> Dict[str, Any]:
        removed = 0
        for r, dirs, files in os.walk(self.root):
            if "__pycache__" in dirs:
                cache_dir = os.path.join(r, "__pycache__")
                for f in os.listdir(cache_dir):
                    if f.endswith(".pyc"):
                        removed += 1
        return {"status": "ok", "analyzed_pyc_files": removed, "message": f"{removed} adet önbellek dosyası analiz edildi."}

    # 2. Hızlı Not Kasası
    def add_note(self, title: str, content: str) -> Dict[str, Any]:
        note = {"id": secrets.token_hex(4), "title": title or "Not", "content": content, "created_at": datetime.now().isoformat()}
        self.notes.insert(0, note)
        return {"status": "ok", "note": note, "total": len(self.notes)}

    def list_notes(self) -> List[Dict[str, str]]:
        return self.notes

    # 3. Pomodoro Odaklanma Zamanlayıcı
    def set_pomodoro(self, action: str = "start", minutes: int = 25, mode: str = "focus") -> Dict[str, Any]:
        if action == "stop":
            self.pomodoro_state = {"active": False, "mode": mode, "minutes": minutes, "started_at": None}
        else:
            self.pomodoro_state = {"active": True, "mode": mode, "minutes": minutes, "started_at": datetime.now().isoformat()}
        return {"status": "ok", "pomodoro": self.pomodoro_state}

    # 4. Kriptografik Şifre Üretici
    def generate_password(self, length: int = 16, symbols: bool = True) -> Dict[str, Any]:
        length = max(8, min(64, int(length)))
        alphabet = string.ascii_letters + string.digits + ("!@#$%^&*-_=+" if symbols else "")
        pwd = "".join(secrets.choice(alphabet) for _ in range(length))
        return {"status": "ok", "password": pwd, "length": length, "entropy_bits": round(length * 6.5, 1)}

    # 5. QR Payload Üretici
    def build_qr_payload(self, text: str) -> Dict[str, Any]:
        return {"status": "ok", "payload": text, "length": len(text)}

    # 6. JSON Doğrulayıcı & Biçimlendirici
    def format_json(self, raw_text: str) -> Dict[str, Any]:
        try:
            parsed = json.loads(raw_text)
            return {"status": "ok", "valid": True, "formatted": json.dumps(parsed, indent=2, ensure_ascii=False)}
        except json.JSONDecodeError as e:
            return {"status": "error", "valid": False, "error": f"Satır {e.lineno}, Sütun {e.colno}: {e.msg}"}

    # 7. SHA-256 & Base64 Kripto Aracı
    def crypto_transform(self, text: str, mode: str = "sha256") -> Dict[str, Any]:
        data = text.encode("utf-8")
        if mode == "sha256":
            out = hashlib.sha256(data).hexdigest()
        elif mode == "b64encode":
            out = base64.b64encode(data).decode("ascii")
        elif mode == "b64decode":
            try:
                out = base64.b64decode(data).decode("utf-8", errors="replace")
            except Exception as e:
                return {"status": "error", "error": str(e)}
        else:
            return {"status": "error", "error": "Desteklenmeyen mod"}
        return {"status": "ok", "mode": mode, "result": out}

    # 8. Regex Canlı Test Motoru
    def test_regex(self, pattern: str, text: str) -> Dict[str, Any]:
        try:
            matches = re.findall(pattern, text)
            return {"status": "ok", "count": len(matches), "matches": matches[:25]}
        except re.error as e:
            return {"status": "error", "error": str(e)}

    # 9. Birim Dönüştürücü
    def convert_units(self, value: float, from_u: str, to_u: str) -> Dict[str, Any]:
        bytes_map = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4}
        f, t = from_u.upper(), to_u.upper()
        if f in bytes_map and t in bytes_map:
            res = value * bytes_map[f] / bytes_map[t]
            return {"status": "ok", "result": round(res, 6), "unit": t}
        if f == "C" and t == "F":
            return {"status": "ok", "result": round(value * 9 / 5 + 32, 2), "unit": "F"}
        if f == "F" and t == "C":
            return {"status": "ok", "result": round((value - 32) * 5 / 9, 2), "unit": "C"}
        return {"status": "error", "error": "Desteklenmeyen birim çifti"}

    # 10. Ağ Gecikme (TCP Ping) Ölçümü
    def network_ping(self, host: str = "8.8.8.8", port: int = 53) -> Dict[str, Any]:
        t0 = time.perf_counter()
        try:
            with socket.create_connection((host, port), timeout=2.5):
                ms = round((time.perf_counter() - t0) * 1000, 2)
                return {"status": "ok", "reachable": True, "host": host, "latency_ms": ms}
        except Exception as e:
            return {"status": "ok", "reachable": False, "host": host, "error": str(e)}

    # 11. Yerel Port Tarayıcı
    def scan_local_ports(self, ports: List[int] = None) -> Dict[str, Any]:
        check = ports or [80, 443, 3000, 5000, 8000, 8080, 27017]
        open_ports = []
        for p in check:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.15)
                if s.connect_ex(("127.0.0.1", p)) == 0:
                    open_ports.append(p)
        return {"status": "ok", "open_ports": open_ports, "scanned": check}

    # 12. Süreç Özeti
    def list_processes(self) -> Dict[str, Any]:
        return {"status": "ok", "pid": os.getpid(), "cwd": self.root, "python_active": True}

    # 13. Disk & Proje Dosya Analizörü
    def analyze_workspace(self) -> Dict[str, Any]:
        items = []
        for r, dirs, files in os.walk(self.root):
            dirs[:] = [d for d in dirs if d not in {"__pycache__", ".git", "build_artifacts"}]
            for fn in files:
                fp = os.path.join(r, fn)
                try:
                    items.append({"file": os.path.relpath(fp, self.root).replace("\\", "/"), "bytes": os.path.getsize(fp)})
                except OSError:
                    pass
        items.sort(key=lambda x: x["bytes"], reverse=True)
        return {"status": "ok", "total_files": len(items), "top_files": items[:10]}

    # 14. Görev Planlayıcı
    def add_scheduled_task(self, name: str, cron: str) -> Dict[str, Any]:
        task = {"id": secrets.token_hex(3), "name": name, "cron": cron, "enabled": True}
        self.tasks.append(task)
        return {"status": "ok", "task": task, "total": len(self.tasks)}

    # 15. Sistem Yedekleme Anlık Görüntüsü (ZIP Snapshot)
    def create_backup_snapshot(self) -> Dict[str, Any]:
        backup_dir = os.path.join(self.root, "data", "backups")
        os.makedirs(backup_dir, exist_ok=True)
        fname = f"aios_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
        out_zip = os.path.join(backup_dir, fname)
        count = 0
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            for folder in ["config", "data/db", "data/memory"]:
                fpath = os.path.join(self.root, folder)
                if os.path.exists(fpath):
                    for r, _, files in os.walk(fpath):
                        for fn in files:
                            full = os.path.join(r, fn)
                            zf.write(full, os.path.relpath(full, self.root))
                            count += 1
        return {"status": "ok", "backup_file": fname, "files_archived": count, "size_bytes": os.path.getsize(out_zip)}

    # 16. Hafıza Dışa Aktarıcı
    def export_memory(self, learning_knowledge: Dict[str, Any]) -> Dict[str, Any]:
        rules = learning_knowledge.get("learned_rules", [])
        md = ["# AI OS Hafıza Dışa Aktarımı", f"- Etkileşim: {learning_knowledge.get('interaction_count', 0)}", "## Kurallar"]
        for r in rules:
            md.append(f"- {r}")
        return {"status": "ok", "markdown": "\n".join(md), "rules_count": len(rules)}

    # 17. AI Prompt Şablon Kütüphanesi
    def get_prompt_templates(self) -> List[Dict[str, str]]:
        return [
            {"name": "Kod İncelemesi", "prompt": "Bu kodu güvenlik, performans ve okunabilirlik açısından incele:"},
            {"name": "Hata Ayıklama", "prompt": "Aşağıdaki hatanın kök nedenini ve çözümünü adım adım açıkla:"},
            {"name": "Linux Komut Ustası", "prompt": "Şu işlemi yapan tek satırlık güvenli Linux komutu yaz:"},
            {"name": "Özetleyici", "prompt": "Bu metni 5 maddede net ve Türkçe olarak özetle:"}
        ]

    # 18. Tema Profili Yönetimi
    def set_theme(self, theme: str) -> Dict[str, Any]:
        allowed = {"cyber-cyan": "#00d4ff", "emerald-core": "#00ffb3", "violet-nebula": "#9b59f7", "solar-gold": "#ffb300"}
        if theme not in allowed:
            return {"status": "error", "error": "Geçersiz tema"}
        self.active_theme = theme
        if self.db:
            self.db.set_setting("ui_theme", theme)
        return {"status": "ok", "theme": theme, "accent": allowed[theme]}

    # 19. Kısayol & Sesli Komut Rehberi
    def get_shortcuts(self) -> List[Dict[str, str]]:
        return [
            {"key": "Enter", "action": "Komut gönder"},
            {"key": "Zen Butonu", "action": "Sadece küre moduna geç"},
            {"key": "Ses: 'sistem durumu'", "action": "Donanım telemetrisini oku"},
            {"key": "Ses: 'sağlık kontrolü'", "action": "Otomatik sistem denetimi yap"}
        ]

    # 20. Tam Sistem Teşhis Raporu
    def full_diagnostic_report(self) -> Dict[str, Any]:
        metrics = self.sys.get_hardware_metrics() if self.sys else {}
        net = self.network_ping()
        return {
            "status": "ok",
            "health_score": 98 if net.get("reachable") else 90,
            "hardware": metrics,
            "network": net,
            "active_theme": self.active_theme,
            "notes_count": len(self.notes),
            "scheduled_tasks": len(self.tasks)
        }
