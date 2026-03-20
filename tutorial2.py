class Instrument:
    def __init__(self, name):
        self.name = name

    def play(self):
        return f"Playing the {self.name}"
    
class Guitar(Instrument):
    def __init__(self, name):
        super().__init__(name)
    def play(self):
        return f"Strumming the {self.name}"
    
class Drum(Instrument):
    def __init__(self, name):
        super().__init__(name)
    def play(self):
        return f"Beating the {self.name}"
    
def concert(instruments):
    for instrument in instruments:
        print(instrument.play())

instruments = [
    Instrument("flute"),
    Guitar("acoustic guitar"),
    Drum("snare drum")
]

concert(instruments)