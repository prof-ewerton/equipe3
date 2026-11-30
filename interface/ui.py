import sqlite3
from services.sobrevivente_service import SobreviventeService 
from services.abrigo_service import abrigoService

class Ui:

    def __init__(self, sobrevivente_service: SobreviventeService):
        self.MENU_OPTIONS = [
            (1, "Sobreviventes", self.menu_entity_one),
            (2, "Abrigo", self.menu_entity_two)
        ]
        self.sobrevivente_service = sobrevivente_service

    def show(self):
        while True:
            print("\n===== Apocalipse Zumbi =====")

            # Exibe as opções dinamicamente
            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")

            print("0 - Sair")

            option = input("Escolha uma opção: ")

            if option == "0":
                print("Encerrando...")
                break

            selected = False

            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break
            
            if not selected:
                print("Opção inválida. Tente novamente.")

    def menu_entity_one(self):
        print("\n===== Apocalipse Zumbi =====")
        print("== Sobreviventes ==")
        
        print("(0) - Retornar ao menu principal")
        print("(1) - Registrar sobrevivente")
        
        option = input("\nEscolha uma opção: ")
        
        if option == "0":
            return
        elif option == "1":
            try:
                name = input("Digite o nome do seu sobrevivente: ")
                age = input("Digite a idade do seu sobrevivente: ")
                infected = input("Seu sobrevivente está infectado?(s/n): ")
                skill = input("Qual a habilidade do seu sobrevivente?(forte/rapido/inteligente): ")
                self.sobrevivente_service.add_sobrevivente(name, age, infected, skill)
            except ValueError as e:
               print(e)
    
    def menu_entity_two(self):
        s = abrigoService()

        while True:
            print("\n===== Apocalipse Zumbi =====")
            print("== Abrigo ==")

            print("(0) - Retornar ao menu principal")
            print("(1) - Registrar abrigo")
            print("(2) - Excluir abrigo")
            print("(3) - Excluir por lote")

            option = input("\nEscolha uma opção: ")

            if option == "0":
                return

            elif option == "1":
                try:
                    nome = input("Digite o nome do seu abrigo: ")
                    capacidade = input("Digite a capacidade do seu abrigo: ")
                    seguro = input("Seu abrigo é seguro?(s/n): ")
                    localizacao = input("Qual a localizacao do seu abrigo?(garanhuns/londrina/miami): ")
                    abrigo = s.add_abrigo(nome, capacidade, seguro, localizacao)
                    print(f"Abrigo cadastrado com sucesso! (ID: {abrigo.id})")
                except ValueError as e:
                    print(e)
                except sqlite3.Error as e:
                    print("Erro no banco de dados:", e)


            elif option == "2":
                try:
                    abrigo_id = input("Digite o ID do abrigo que deseja excluir: ")
                    confirmacao = input(f"Tem certeza que deseja excluir este abrigo? (s/n): ")

                    if confirmacao.lower() == "s":
                        s.delete_abrigo(abrigo_id)
                        print("Abrigo excluído com sucesso!")
                    else:
                        print("Exclusão cancelada.")
                except ValueError as e:
                    print(e)
                except sqlite3.Error as e:
                    print("Erro no banco de dados:", e)
                    
            elif option == "3":
                try:
                    escolha_possivel = ["tipo","boolean","integer"]
                    escolha_lote = input("Digite o lote que deseja excluir (tipo/boolean/integer): ")
                    
                    if escolha_lote not in escolha_possivel:
                        print("Escolha de lote invalida")
                        
                    elif escolha_lote == "tipo":
                        input_tipo = input("Qual o nome dos abrigos que você deseja excluir?")
                        confirmacao = input("Tem certeza que deseja excluir estes abrigos? (s/n): ")
                        if confirmacao.lower() == "s":
                            s.delete_tipo(input_tipo)
                            print("Abrigos excluídos com sucesso!")
                        else:
                            print("Exclusão cancelada.")
                            
                    elif escolha_lote == "boolean":
                        input_boolean = input("Voce quer apagar os abrigos seguros ou nao-seguros?")
                        if input_boolean.strip() == "seguros":
                            input_seguro = True
                            s.delete_boolean(input_seguro)
                            print("Abrigos excluídos com sucesso!")
                        elif input_boolean.strip() == "nao-seguros"
                            input_seguro = False
                            s.delete_boolean(input_seguro)
                            print("Abrigos excluídos com sucesso!")
                        else:
                            print("Escolha invalida")

                            
                    elif escolha_lote == "integer":
                        input_integer = int(input("Qual a capacidade do abrigo que voce quer apagar?"))
                        confirmacao = input("Tem certeza que deseja excluir estes abrigos? (s/n): ")
                        if confirmacao.lower() == "s":
                            s.delete_integer(input_integer)
                            print("Abrigos excluídos com sucesso!")
                        else:
                            print("Exclusão cancelada.")
                        
                except ValueError as e:
                    print(e)
                except sqlite3.Error as e:
                    print("Erro no banco de dados:", e)

            else:
                print("Opção inválida. Tente novamente.")