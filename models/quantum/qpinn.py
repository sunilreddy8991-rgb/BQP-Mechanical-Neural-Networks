import torch
import torch.nn as nn

from models.quantum.quantum_layer import QuantumLayer


class QAPINN(nn.Module):

    def __init__(self, n_qubits=3):

        super().__init__()

        self.quantum = QuantumLayer(
            n_qubits=n_qubits
        )

        self.fc1 = nn.Linear(n_qubits, 32)
        self.fc2 = nn.Linear(32, 32)
        self.fc3 = nn.Linear(32, 1)

        self.act = nn.Tanh()

        self.quantum_features = None
        self.layer1 = None
        self.layer2 = None

    def forward(self, x, t):

        xt = torch.cat(
            [
                x.float(),
                t.float()
            ],
            dim=1
        )

        q = self.quantum(xt).float()

        self.quantum_features = q.detach().cpu()

        l1 = self.act(
            self.fc1(q)
        )

        self.layer1 = l1.detach().cpu()

        l2 = self.act(
            self.fc2(l1)
        )

        self.layer2 = l2.detach().cpu()

        out = self.fc3(l2)

        return out

    def get_feature_maps(self):

        return {

            "quantum": self.quantum_features,

            "layer1": self.layer1,

            "layer2": self.layer2

        }