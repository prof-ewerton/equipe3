from entities.infectado_entity import Infectado
from database.infectado_repository import InfectadoRepository

class InfectadoService:
    
    def find_with_idfilter(self, search_filter, repository):
        repo = repository
        
        registros = repo.find_with_idfilter(search_filter)
        
        entities = []
        
        for registro in registros:
            entities.append(Infectado(registro[0], registro[1], registro[2]))
                            
        return entities
    
    def find_with_typefilter(self, search_filter, repository):
        repo = repository
        
        registros = repo.find_with_typefilter(search_filter)
        
        entities = []
        
        for registro in registros:
            entities.append(Infectado(registro[0], registro[1], registro[2]))
                            
        return entities
    
    def find_with_alivefilter(self, search_filter, repository):
        repo = repository
        
        registros = repo.find_with_alivefilter(search_filter)
        
        entities = []
        
        for registro in registros:
            entities.append(Infectado(registro[0], registro[1], registro[2]))
                            
        return entities
    
    def find_with_lootfilter(self, search_filter, repository):
        repo = repository
        
        registros = repo.find_with_lootfilter(search_filter)
        
        entities = []
        
        for registro in registros:
            entities.append(Infectado(registro[0], registro[1], registro[2]))
                            
        return entities