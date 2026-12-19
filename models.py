class CelestialObject:
    def __init__(self,name,constellation,distance_ly,magnitude):
        self.name=name
        self.constellation=constellation
        self.distance_ly=distance_ly
        self.magnitude=magnitude

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Constellation: {self.constellation}")
        print(f"light year: {self.distance_ly}")
        print(f"magnitude value: {self.magnitude}")

class Star(CelestialObject):
    def __init__(self,name,constellation,distance_ly,magnitude,spectral_type):
        super().__init__(name, constellation,distance_ly, magnitude)
        self.spectral_type=spectral_type

    def show_info(self):
        print("--STAR--")
        print()
        super().show_info()
        print(f"spectral_type: {self.spectral_type}")
    
    def to_dict(self):
        return {
            "type": "Star",
            "name": self.name,
            "constellation": self.constellation,
             "distance_ly": self.distance_ly,
            "magnitude": self.magnitude,
            "spectral_type": self.spectral_type
        }
class Planet(CelestialObject):
    def __init__(self, name, constellation, distance_ly, magnitude,host_star):
        super().__init__(name, constellation, distance_ly, magnitude)
        self.host_star=host_star
    
    def show_info(self):
        print("--PLANET--")
        print()
        super().show_info()
        print(f"Host_star: {self.host_star}")
    def to_dict(self):
        return {
            "type": "Planet",
            "name": self.name,
            "constellation": self.constellation,
            "distance_ly": self.distance_ly,
            "magnitude": self.magnitude,
            "host_star": self.host_star
        }
