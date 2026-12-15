from pathlib import Path
import subprocess
import tempfile
import shutil
from lunar_converter.engines.documents.office import extract_document

from lunar_converter.engines.documents.spreadsheets import extract_workbook
from lunar_converter.engines.documents.slides import extract_slides

FILTERS = {
    ".doc": ("docx", "Office Open XML Text"),
    ".xls": ("xlsx", "Calc MS Excel 2007 XML"),
    ".ods": ("xlsx", "Calc MS Excel 2007 XML"),
    ".ppt": ("pptx", "Impress MS PowerPoint 2007 XML"),
    ".odp": ("pptx", "Impress MS PowerPoint 2007 XML"),
}

def extract_doc(source, target, soffice, pandoc=None):
    source, soffice = Path(source), Path(soffice)
    if not soffice.is_absolute() or not soffice.is_file() or soffice.suffix.lower() in {".bat", ".cmd", ".ps1"}:
        raise ValueError("Trusted absolute LibreOffice executable required")
    if source.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("DOC exceeds input limit")
    suffix = source.suffix.lower()
    if suffix not in FILTERS:
        raise ValueError("Unsupported legacy format")
    extension, filter_name = FILTERS[suffix]
    with tempfile.TemporaryDirectory(prefix="lunar-legacy-") as directory:
        root = Path(directory).resolve()
        profile = root / "profile"
        profile.mkdir()
        user = profile / "user"
        user.mkdir()
        (user / "registrymodifications.xcu").write_text(
            '<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Common/Security/Scripting"><prop oor:name="MacroSecurityLevel" oor:op="fuse"><value>3</value></prop></item></oor:items>', encoding="utf-8")
        staged = root / ("input" + suffix)
        shutil.copyfile(source, staged)
        output = root / "output"
        output.mkdir()
        result = subprocess.run([str(soffice), "-env:UserInstallation=" + profile.as_uri(),
            "--headless", "--norestore", "--convert-to", extension + ":" + filter_name,
            "--outdir", str(output), str(staged)], cwd=root, shell=False,
            capture_output=True, timeout=120)
        converted = output / ("input." + extension)
        if result.returncode or not converted.is_file():
            raise ValueError("LibreOffice conversion failed")
        if extension == "xlsx":
            return extract_workbook(converted, target)
        if extension == "pptx":
            return extract_slides(converted, target)
        return extract_document(converted, target, pandoc)
