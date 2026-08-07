import pennylane as qml


class QuantumBackend:

    def __init__(self):

        self.backend = "default.qubit"

        self.device = None

    def simulator(
        self,
        wires=3
    ):

        self.backend = "default.qubit"

        self.device = qml.device(

            "default.qubit",

            wires=wires

        )

        return self.device

    def lightning(
        self,
        wires=3
    ):

        self.backend = "lightning.qubit"

        self.device = qml.device(

            "lightning.qubit",

            wires=wires

        )

        return self.device

    def get_backend(self):

        return self.backend