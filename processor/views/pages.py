from django.http import HttpResponse
from django.shortcuts import render

from processor.forms import ProcessarXMLForm
from processor.services.xml_processor import processar_xml_arquivo


def main(request):
    return render(request, "processor/main.html")


def processar(request):

    if request.method == "POST":

        form = ProcessarXMLForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            arquivo = form.cleaned_data["arquivo"]
            nf = form.cleaned_data["nf"]

            dados_emit = {
                "CNPJ": form.cleaned_data["CNPJ"],
                "IE": form.cleaned_data["IE"],
                "xNome": form.cleaned_data["xNome"],
                "xLgr": form.cleaned_data["xLgr"],
                "nro": form.cleaned_data["nro"],
                "xCpl": form.cleaned_data["xCpl"],
                "xBairro": form.cleaned_data["xBairro"],
                "cMun": form.cleaned_data["cMun"],
                "xMun": form.cleaned_data["xMun"],
                "CEP": form.cleaned_data["CEP"],
                "UF": form.cleaned_data["UF"],
            }

            try:

                nome_arquivo, xml_string = processar_xml_arquivo(
                    arquivo,
                    nf,
                    dados_emit["UF"],
                    dados_emit,
                    remover_cobilling=form.cleaned_data["cobilling"],
                )

                return HttpResponse(
                    xml_string,
                    content_type="application/xml",
                    headers={
                        "Content-Disposition": (
                            f'attachment; filename="{nome_arquivo}"'
                        )
                    },
                )

            except Exception as e:

                return render(
                    request,
                    "processor/processar.html",
                    {
                        "form": form,
                        "erro": str(e),
                    },
                )

    else:

        form = ProcessarXMLForm()

    return render(
        request,
        "processor/processar.html",
        {
            "form": form,
        },
    )