from django.shortcuts import render
from django.http import JsonResponse, FileResponse, Http404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .services.file_converter import convert_file

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONVERTER_DIR = os.path.join(BASE_DIR, "media/file_converter")


# ==========================================================
# FILE CONVERTER
# ==========================================================

def file_converter(request):
    return render(request, "file_converter.html")


@csrf_exempt
def converter_process(request):

    if request.method == "POST":

        file = request.FILES.get("file")
        conversion_type = request.POST.get("conversion_type")

        if not file or not conversion_type:
            return JsonResponse({"success": False})

        try:
            session_id, files = convert_file(file, conversion_type)

            return JsonResponse({
                "success": True,
                "session_id": session_id,
                "files": files
            })

        except Exception as e:
            return JsonResponse({
                "success": False,
                "error": str(e)
            })

    return JsonResponse({"success": False})

def converter_download(request, filename):

    path = os.path.join(CONVERTER_DIR, filename)

    if not os.path.exists(path):
        raise Http404("File not found")

    ext = os.path.splitext(path)[1]

    return FileResponse(
        open(path, "rb"),
        as_attachment=True,
        filename=f"Files_Converter by mediaTools{ext}"
    )


# ==========================================================
# CLEANUP - FILE CONVERTER
# ==========================================================

@csrf_exempt
@require_POST
def converter_cleanup(request):

    data = json.loads(request.body)
    session_id = data.get("session_id")

    if not session_id:
        return JsonResponse({"status": "error"})

    for file in os.listdir(CONVERTER_DIR):
        if file.startswith(session_id):
            os.remove(os.path.join(CONVERTER_DIR, file))

    return JsonResponse({"status": "deleted"})
