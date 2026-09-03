import os
import xml.etree.ElementTree as ET

from .emit_service import criar_emit
from processor.utils.xml import indent


def _remover_registros_cobilling(root):
    """
    Remove blocos <NFComVivo> cujo billing possua algum
    <conceitoFaturavel> do tipo REPASSELD (repasse de cobilling).
    """

    parent_map = {
        filho: pai
        for pai in root.iter()
        for filho in pai
    }

    for nfcom_vivo in root.findall(".//NFComVivo"):

        billing = nfcom_vivo.find("billing")

        if billing is None:
            continue

        conceitos = billing.findall(".//conceitoFaturavel")

        tem_repasseld = any(
            (conceito.text or "").strip().upper().startswith("REPASSELD")
            for conceito in conceitos
        )

        if tem_repasseld:
            pai = parent_map.get(nfcom_vivo)
            if pai is not None:
                pai.remove(nfcom_vivo)


def processar_xml_arquivo(arquivo, nf, uf, dados_emit, remover_cobilling=False):
    """
    Processa um XML enviado pelo Django e retorna:

        (nome_arquivo, xml_string)

    arquivo -> request.FILES["arquivo"]
    """

    tree = ET.parse(arquivo)
    root = tree.getroot()

    # Converte loteNFCom -> loteSincNFCom
    if root.tag == "loteNFCom":
        root.tag = "loteSincNFCom"

    for nfcom_vivo in root.findall(".//NFComVivo"):

        # Remove infNFCom existente
        inf_nfcom = nfcom_vivo.find("infNFCom")
        if inf_nfcom is not None:
            nfcom_vivo.remove(inf_nfcom)

        billing = nfcom_vivo.find("billing")

        if billing is None:
            raise ValueError("Tag <billing> não encontrada")

        dt_geracao = billing.findtext("dt_geracao_fatura")

        if not dt_geracao:
            raise ValueError("dt_geracao_fatura não encontrada")

        dh_recbto = f"{dt_geracao}T13:00:00+03:00"
        dh_emi = f"{dt_geracao}T15:00:00+03:00"

        nprot = nf + "1177777"

        cMun = dados_emit["cMun"]

        ch_nfcom = (
            cMun
            + "255815700016262ZZZ"
            + nf
            + "11777777771"
        )

        ch_qrCodNF = (
            "4127020255815705182462ZZZ"
            + nf
            + "11777777771"
        )

        qr = (
            f"http://dfe-portal.svrs.{uf.lower()}.gov.br/NFCom/QRCode"
            f"?chNFCom={ch_qrCodNF}&tpAmb=1"
        )

        inf_sinc = ET.Element("infSincNFCom")

        ET.SubElement(inf_sinc, "chNFCom").text = ch_nfcom
        ET.SubElement(inf_sinc, "dhRecbto").text = dh_recbto
        ET.SubElement(inf_sinc, "dhEmi").text = dh_emi
        ET.SubElement(inf_sinc, "nProt").text = nprot
        ET.SubElement(inf_sinc, "cStat").text = "100"
        ET.SubElement(inf_sinc, "xMotivo").text = "Autorizado o Uso da NFCom"
        ET.SubElement(inf_sinc, "qrCodNFCom").text = qr

        emit = criar_emit(dados_emit)
        inf_sinc.append(emit)

        ET.SubElement(inf_sinc, "tipo_retorno").text = "N"

        idx = list(nfcom_vivo).index(billing)
        nfcom_vivo.insert(idx + 1, inf_sinc)

    if remover_cobilling:
        _remover_registros_cobilling(root)

    indent(root)

    nome_original, extensao = os.path.splitext(arquivo.name)

    if nome_original.startswith("NFCOM_"):
        nome_saida = nome_original.replace(
            "NFCOM_",
            "NFCOM_SINC_",
            1
        )
    else:
        nome_saida = nome_original + "_SINC"

    xml_string = ET.tostring(
        root,
        encoding="UTF-8",
        xml_declaration=True,
        short_empty_elements=False,
    ).decode("UTF-8")

    xml_string = xml_string.replace(
        "<?xml version='1.0' encoding='UTF-8'?>",
        '<?xml version="1.0" encoding="UTF-8"?>',
    )

    xml_string = xml_string.replace(
        "<codigoEOTLocal />",
        "<codigoEOTLocal></codigoEOTLocal>",
    )

    xml_string = xml_string.replace(
        "<codigoEOTLD />",
        "<codigoEOTLD></codigoEOTLD>",
    )

    return f"{nome_saida}{extensao}", xml_string