"""Reprodução do encaminhamento de um cadastro, sem rede nem dados pessoais."""


def encaminhar(evento, fila):
    codigo = evento["codigo"].strip()
    if not codigo:
        raise ValueError("Informe o código do contato.")
    if codigo in fila:
        return "Já encaminhado"
    fila[codigo] = {
        "origem": evento["origem"],
        "interesse": evento["interesse"],
        "resposta": "Aguardando",
    }
    return "Entregue"


if __name__ == "__main__":
    fila = {}
    exemplo = {"codigo": "L-024", "origem": "Busca", "interesse": "Orçamento"}
    print(encaminhar(exemplo, fila))
    print(encaminhar(exemplo, fila))
    assert len(fila) == 1
    print(fila)
