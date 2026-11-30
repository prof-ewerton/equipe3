class Infectado:
    def __init__(
            self,
            type_infect:str,
            alive:bool,
            loot:str
            ) -> None:
        self.type = type_infect
        self.alive = alive
        self.loot = loot
        