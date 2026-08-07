import torch
import torch.nn as nn
import pennylane as qml


class QuantumLayer(nn.Module):

    def __init__(
        self,
        n_qubits=3,
        n_layers=2
    ):

        super().__init__()

        self.n_qubits = n_qubits
        self.n_layers = n_layers

        self.dev = qml.device(
            "default.qubit",
            wires=n_qubits
        )

        self.last_output = None

        @qml.qnode(
            self.dev,
            interface="torch",
            diff_method="backprop"
        )
        def circuit(inputs, weights):

            qml.AngleEmbedding(
                inputs[:n_qubits],
                wires=range(n_qubits)
            )

            qml.BasicEntanglerLayers(
                weights,
                wires=range(n_qubits)
            )

            return [
                qml.expval(qml.PauliZ(i))
                for i in range(n_qubits)
            ]

        self.circuit = circuit

        self.weights = nn.Parameter(

            0.01 * torch.randn(

                (n_layers, n_qubits),

                dtype=torch.float32

            )

        )

    def forward(self, x):

        # Development mode: limit batch size
        outputs = []

        for sample in x:

            result = self.circuit(
                sample.float(),
                self.weights
            )

            outputs.append(torch.stack(result))

        outputs = torch.stack(outputs).float()

        self.last_output = outputs.detach().cpu()

        return outputs
    
    

    def get_quantum_features(self):

        return self.last_output

    def get_circuit_info(self):

        return {

            "qubits": self.n_qubits,

            "layers": self.n_layers,

            "parameters": self.weights.numel(),

            "encoding": "AngleEmbedding",

            "entanglement": "BasicEntanglerLayers",

            "measurement": "Pauli-Z Expectation"

        }