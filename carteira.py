import json                                        
from transacao import *                  

class Carteira:                                     

    arquivo = "transacoes.json"     # atributo de classe: nome do arquivo JSON onde as transações são salvas

    @staticmethod
    def carregar_dados():         # carrega e retorna as transações do arquivo, se n eistir retorna lista vazia
        try:                                        
            with open(Carteira.arquivo, "r", encoding="utf-8") as f:  
                return json.load(f)                # lê o JSON do arquivo e converte em objeto Python lista/dicionários
        except FileNotFoundError:                  
            return []                             

    @staticmethod
    def salvar_dados(dados):                       # salva como JSON no arquivo
        
        with open(Carteira.arquivo, "w", encoding="utf-8") as f:   
            json.dump(dados, f, indent=4, ensure_ascii=False)      # grava os dados em JSON, com indent para legibilidade

    @classmethod
    def adicionar_transacao(cls, tipo, valor, descricao=""):  # cria e adiciona nova transação
       
        transacoes = cls.carregar_dados()            # carrega a lista atual de transações do arquivo
        nova = Transacao(tipo, valor, descricao)     # cria um objeto Transacao com os parâmetros fornecidos
        transacoes.append(nova.to_dict())            # converte o objeto para dicionário e adiciona à lista
        cls.salvar_dados(transacoes)                 # salva a lista atualizada de volta no arquivo JSON

    @classmethod
    def listar_transacoes(cls):                     # retorna todas as transações
        
        return cls.carregar_dados()                 # chama carregar_dados e devolve o resultado

    @classmethod
    def calcular_saldo(cls):                        # calcula o saldo com base nas transações

        transacoes = cls.carregar_dados()          # obtém a lista de transações cada item esperado como dict
        saldo = 0                                  # inicia o acumulador do saldo em zero
        for t in transacoes:                       # itera sobre cada transação (t é um dicionário)
            if t["tipo"] == "receita":             # se o campo tipo for receita
                saldo += t["valor"]                # adiciona o valor ao saldo
            elif t["tipo"] == "despesa":           # se o campo tipo for despesa
                saldo -= t["valor"]                # subtrai o valor do saldo
            # se houver outros tipos não esperados, eles são ignorados 
        return saldo                               # retorna o saldo final calculado
