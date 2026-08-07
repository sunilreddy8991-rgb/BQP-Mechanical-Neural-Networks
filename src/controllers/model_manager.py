class ModelManager:

    def __init__(self):

        self.classical = None

        self.quantum = None

    def set_classical(

        self,

        model

    ):

        self.classical = model

    def set_quantum(

        self,

        model

    ):

        self.quantum = model

    def get_classical(self):

        return self.classical

    def get_quantum(self):

        return self.quantum