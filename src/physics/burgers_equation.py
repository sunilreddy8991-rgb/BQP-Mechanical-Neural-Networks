import torch
import numpy as np


class BurgersEquation:

    def __init__(self):

        self.nu = 0.01 / np.pi

    def generate_training_points(

        self,

        n_f=32,

        n_ic=8,

        n_bc=8

    ):

        # Physics Points

        x_f = torch.rand(n_f, 1) * 2 - 1
        t_f = torch.rand(n_f, 1)

        x_f = x_f.float()
        t_f = t_f.float()

        x_f.requires_grad_(True)
        t_f.requires_grad_(True)

        # Initial Condition

        x_ic = (torch.rand(n_ic, 1) * 2 - 1).float()

        t_ic = torch.zeros_like(x_ic)

        u_ic = -torch.sin(np.pi * x_ic)

        # Boundary

        t_bc = torch.rand(n_bc, 1).float()

        x_left = -torch.ones_like(t_bc)

        x_right = torch.ones_like(t_bc)

        u_left = torch.zeros_like(t_bc)

        u_right = torch.zeros_like(t_bc)

        return {

            "x_f": x_f,

            "t_f": t_f,

            "x_ic": x_ic,

            "t_ic": t_ic,

            "u_ic": u_ic,

            "x_left": x_left,

            "x_right": x_right,

            "t_bc": t_bc,

            "u_left": u_left,

            "u_right": u_right

        }

    def residual(

        self,

        model,

        x,

        t

    ):

        u = model(

            x,

            t

        )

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