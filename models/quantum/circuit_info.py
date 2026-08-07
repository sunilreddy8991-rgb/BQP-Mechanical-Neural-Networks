class CircuitInfo:

    def __init__(

        self,

        qubits=3,

        layers=2

    ):

        self.qubits = qubits

        self.layers = layers

        self.encoding = "AngleEmbedding"

        self.entanglement = "BasicEntanglerLayers"

        self.measurement = "PauliZ Expectation"

    def summary(self):

        return {

            "Qubits": self.qubits,

            "Layers": self.layers,

            "Encoding": self.encoding,

            "Entanglement": self.entanglement,

            "Measurement": self.measurement

        }