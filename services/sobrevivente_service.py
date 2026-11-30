from database.sobrevivente_repository import SobreviventeRepository
from entities.sobrevivente import Sobrevivente

class SobreviventeService:
    def __init__(self, repository: SobreviventeRepository):
        self.repository = repository
        
    def add_sobrevivente(self, name, age, infected, skill):
        skill_cat = ["forte", "inteligente", "rapido"]
        infected_vals = ["s", "n"]
        
        if name.strip() == "":
            raise ValueError("O nome do sobrevivente não pode ser vazio")
        if not age.isdigit():
            raise ValueError("A idade deve ser um número positivo")
        if not infected.lower() in infected_vals:
            raise ValueError("Infectado só pode receber s ou n como valor")
        if not skill in skill_cat:
            raise ValueError("A categoria da habilidade não é valida")
        
        infec_bool = True if infected.lower() == "s" else False
        age = int(age)

        self.repository.create_sobrevivente(
            name=name,
            age=age,
            infected=infec_bool,
            skill=skill
        )
        
    def read_sobrevivente(self, id):
        data = self.repository.read_sobrevivente(id)
        return Sobrevivente(data[0], data[1], data[2], data[3], data[4])
    
    def skill_values(self):
        skill_vals = self.repository.skill_values()
        skill_vals_clean = [val[0] for val in skill_vals]
        return skill_vals_clean
    
    def update_sobrevivente(self, id, name, age, infected, skill):
        infected_vals = ["s", "n"]
        
        if name.strip() == "":
            raise ValueError("O nome do sobrevivente não pode ser vazio")
        if not age.isdigit():
            raise ValueError("A idade deve ser um número positivo")
        if not infected.lower() in infected_vals:
            raise ValueError("Infectado só pode receber s ou n como valor")
        
        age = int(age)
        is_infected = 0 if infected.lower() == "n" else 1
        
        self.repository.update_sobrevivente(id, name, age, is_infected, skill)