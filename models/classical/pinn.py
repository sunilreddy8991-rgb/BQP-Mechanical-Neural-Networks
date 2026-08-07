import torch
import torch.nn as nn


class PINN(nn.Module):

    def __init__(self):

        super().__init__()

        self.fc1 = nn.Linear(2, 32)
        self.fc2 = nn.Linear(32, 32)
        self.fc3 = nn.Linear(32, 32)
        self.fc4 = nn.Linear(32, 1)

        self.act = nn.Tanh()

        self.layer1 = None
        self.layer2 = None
        self.layer3 = None

    def forward(self, x, t):

        xt = torch.cat([x, t], dim=1)

        l1 = self.act(self.fc1(xt))
        self.layer1 = l1.detach().cpu()

        l2 = self.act(self.fc2(l1))
        self.layer2 = l2.detach().cpu()

        l3 = self.act(self.fc3(l2))
        self.layer3 = l3.detach().cpu()

        out = self.fc4(l3)

        return out

    def get_feature_maps(self):

        return {

            "layer1": self.layer1,

            "layer2": self.layer2,

            "layer3": self.layer3

        }