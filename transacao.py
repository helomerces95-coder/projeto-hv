class Transacao:
    def __init__(self, tipo, valor, descricao=""):
        # inicializa uma transação com tip, valor e descrição
        self.tipo = tipo
        self.valor = valor
        self.descricao = descricao

    def to_dict(self):
        # converte a transação em dic para salvar em json
        return {
            "tipo": self.tipo,
            "valor": self.valor,
            "descricao": self.descricao
        }
