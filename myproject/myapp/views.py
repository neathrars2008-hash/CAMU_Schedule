from pathlib import Path

from django.http import FileResponse


def schedule(request):
    html_file = Path(__file__).resolve().parent / "static" / "boot"
    return FileResponse(html_file.open("rb"), content_type="text/html")
