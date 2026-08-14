from django.http import JsonResponse

from processor.services.preset_service import obter_preset


def preset_json(request, nome):
    preset = obter_preset(nome)

    if preset is None:
        return JsonResponse(
            {"erro": "Preset não encontrado"},
            status=404
        )

    return JsonResponse(preset)