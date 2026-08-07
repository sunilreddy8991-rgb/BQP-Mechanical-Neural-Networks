import torch
import numpy as np


class PINNEngine:

    def __init__(self, model):

        self.model = model

        self.nu = 0.01 / np.pi

    def residual(
        self,
        x,
        t
    ):

        u = self.model(x, t)

        u_t = torch.autograd.grad(
            u,
            t,
            grad_outputs=torch.ones_like(u),
            create_graph=True
        )[0]

        u_x = torch.autograd.grad(
            u,
            x,
            grad_outputs=torch.ones_like(u),
            create_graph=True
        )[0]

        u_xx = torch.autograd.grad(
            u_x,
            x,
            grad_outputs=torch.ones_like(u_x),
            create_graph=True
        )[0]

        return (

            u_t

            +

            u * u_x

            -

            self.nu * u_xx

        )