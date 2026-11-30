import sqlite3
from services.sobrevivente_service import SobreviventeService 
from services.abrigo_service import abrigoService
from services.infectado_service import InfectadoService

class Ui:

    def __init__(self, sobrevivente_service: SobreviventeService):
        self.MENU_OPTIONS = [
            (1, "Sobreviventes", self.menu_entity_one),
            (2, "Abrigo", self.menu_entity_two),
            (3, "Buscar", self.menu_buscar_filtro)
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
        print("(2) - Alterar sobrevivente")
        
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
            except sqlite3.Error as e:
                print(f"Erro ao realizar operação no banco: {e}")
            
        elif option == "2":
            try:
                id = input("Qual o id do sobrevivente que você quer alterar?: ")
                sobrevivente = self.sobrevivente_service.read_sobrevivente(id)
                infectado = "não" if sobrevivente.infected == 0 else "sim"
                print(
                    f"id:{sobrevivente.id}\nname:{sobrevivente.name}\nage:{sobrevivente.age}\ninfectado?:{sobrevivente.infected}\nhabilidade:{sobrevivente.skill}"
                      )
                new_name = input("Novo nome: ")
                new_age = input("Nova idade: ")
                new_infected = input("Novo estado de infecção(s/n): ")
                
                skill_vals = self.sobrevivente_service.skill_values()
                print(f"habilidade já existentes: {skill_vals}")
                new_skill = input("Nova habilidade do sobrevivente: ")
                
                confirm = input("\nConfirma a alteração?(s/n): ")
                confirm_vals = ["s", "n"]
                
                if not confirm.lower() in confirm_vals:
                    print("Valor de confirmação não aceito")
                
                if confirm.lower() == "s":   
                    self.sobrevivente_service.update_sobrevivente(
                        id, new_name, new_age, new_infected, new_skill
                        )
                    print("Sobrevivente alterado com sucesso")
                
                else:
                    print("Sobrevivente não foi alterado")
                    
            except ValueError as e:
               print(e)
            except sqlite3.Error as e:
                print(f"Erro ao realizar operação no banco: {e}")
        else:
            print("Opção inválida. Tente novamente.")
    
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
                        elif input_boolean.strip() == "nao-seguros":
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
                
    def menu_buscar_filtro(self):
        service = InfectadoService()
        
        print("\n===== Apocalipse Zumbi =====")
        print("== Buscar Infectado ==")
        
        print("(0) - Retornar ao menu principal")
        print("(1) - Buscar por Id")
        print("(2) - Buscar por Tipo")
        print("(3) - Buscar por Loot")
        print("(4) - Buscar por Estado (Vivo ou morto)")

        option = int(input("\nEscolha um filtro: "))
            
        if option == 0:
            return
        
        elif option == 1:
            search_filter = input("Digite o id: ")
            entidades = service.find_with_idfilter(search_filter)
            self.show_entities(entidades)
            input("digite enter para continuar...")
        
        elif option == 2:
            search_filter = input("Digite o Tipo: ")
            entidades = service.find_with_typefilter(search_filter)
            self.show_entities(entidades)
            input("digite enter para continuar...")
            
        elif option == 3:
            search_filter = input("Digite o Loot: ")
            entidades = service.find_with_lootfilter(search_filter)
            self.show_entities(entidades)
            input("digite enter para continuar...")
            
        elif option == 4:
            search_filter = input("Digite o estado: ")
            estados = {"vivo" : 1, "morto" : 0}
            estados.get(search_filter.lower())
            entidades = service.find_with_idfilter(search_filter)
            self.show_entities(entidades)
            input("digite enter para continuar...")

    def show_entities(self, entities):
        for entidade in entities:
            print("tipo: ", entidade.type)
            print("Vivo: ", entidade.alive)
            print("Loot: ", entidade.loot)
            
            