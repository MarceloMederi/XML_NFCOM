import xml.etree.ElementTree as ET


def criar_emit(dados_emit):
    emit = ET.Element("emit")

    ET.SubElement(emit, "CNPJ").text = dados_emit["CNPJ"]
    ET.SubElement(emit, "IE").text = dados_emit["IE"]
    ET.SubElement(emit, "xNome").text = dados_emit["xNome"]

    ender = ET.SubElement(emit, "enderEmit")

    ET.SubElement(ender, "xLgr").text = dados_emit["xLgr"]

    # Tag obrigatória
    ET.SubElement(ender, "nro").text = dados_emit.get("nro", "")

    ET.SubElement(ender, "xCpl").text = dados_emit["xCpl"]
    ET.SubElement(ender, "xBairro").text = dados_emit["xBairro"]
    ET.SubElement(ender, "cMun").text = dados_emit["cMun"]
    ET.SubElement(ender, "xMun").text = dados_emit["xMun"]
    ET.SubElement(ender, "CEP").text = dados_emit["CEP"]
    ET.SubElement(ender, "UF").text = dados_emit["UF"]

    return emit