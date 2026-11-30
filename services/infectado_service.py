from entities.infectado_entity import Infectado
from database.infectado_repository import InfectadoRepository

class InfectadoService:
    
    def find_with_filter(self, search_filter, repository):
        repo = repository
        
        registros = repo.find_with_typefilter(search_filter)
        
        entities = []
        
        for registro in registros:
            entities.append(Infectado(registro[0], registro[1], registro[2]))
                            
        return entities
                