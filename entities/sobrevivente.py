class Sobrevivente:
    def __init__(
            self,
            id,
            name:str,
            age:int,
            infected:bool,
            skill:str
        ) -> None:
        self.id = id
        self.name = name
        self.age = age
        self.infected = infected
        self.skill = skill