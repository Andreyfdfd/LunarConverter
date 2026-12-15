from pathlib import Path
import subprocess

def recognize_image(image, tesseract, languages="rus+eng", timeout=120):
    image, executable = Path(image), Path(tesseract)
    if not executable.is_absolute() or not executable.is_file() or executable.suffix.lower() in {".bat", ".cmd", ".ps1"}:
        raise ValueError("Trusted absolute Tesseract executable required")
    if languages not in {"rus", "eng", "rus+eng", "eng+rus"}:
        raise ValueError("Unsupported OCR languages")
    if not image.is_file() or image.stat().st_size > 32 * 1024 * 1024:
        raise ValueError("Invalid OCR image or input exceeds limit")
    result = subprocess.run([str(executable), str(image.resolve()), "stdout", "-l", languages],
        shell=False, capture_output=True, timeout=timeout)
    if result.returncode:
        raise ValueError("Tesseract recognition failed")
    if len(result.stdout) > 8 * 1024 * 1024:
        raise ValueError("OCR output exceeds limit")
    return result.stdout.decode("utf-8")
