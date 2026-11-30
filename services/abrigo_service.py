from entities.abrigo_entity import Abrigo
from database.abrigo_repository import abrigoRepository

class abrigoService:

    def __init__(self):
        self.repository= abrigoRepository()

    def _validar_dados(self, nome, capacidade, seguro, localizacao):
        localicao_possivel = ["garanhuns", "londrina", "miami"]
        opcoes_possiveis = ["s", "n"]

        if nome.strip() == "":
            raise ValueError("O nome do abrigo não pode ser vazio")

        try:
            capacidade_int = int(capacidade)
        except ValueError:
            raise ValueError("A capacidade deve ser um número inteiro")

        if capacidade_int < 0:
            raise ValueError("A capacidade do abrigo não pode ser negativa")

        if seguro.lower() not in opcoes_possiveis:
            raise ValueError("A seguridade só pode receber s ou n como valor")

        if localizacao not in localicao_possivel:
            raise ValueError("Essa localização não se encaixa entre as disponíveis")

        seguro_bool = True if seguro.lower() == "s" else False
        return nome.strip(), capacidade_int, seguro_bool, localizacao

    def add_abrigo(self, nome, capacidade, seguro, localizacao) -> Abrigo:
        nome_limpo, capacidade_int, seguro_bool, localizacao = self._validar_dados(
            nome, capacidade, seguro, localizacao
        )
        return self.repository.create(
            nome_limpo,
            capacidade_int,
            seguro_bool,
            localizacao
        )
    def delete_abrigo(self, abrigo_id):
        return self.repository.delete(abrigo_id)
    # Eu poderia criar um metodo no repository para buscar um id especifico no banco
    # Para que que dessa forma eu pudesse checar se o id existe de fato e so assim excluir
    # Mas foge do escopo do requisito

    # Deletes de lote
    def delete_tipo(self, abrigo_tipo):
        return self.repository.delete_tipo(abrigo_tipo)
    
    def delete_boolean(self, abrigo_boolean):
        return self.repository.delete_boolean(abrigo_boolean)
    
    def delete_integer(self, abrigo_integer):
        return self.repository.delete_integer(abrigo_integer)