import torch


class PhysicsLoss:

    def __init__(self, equation):

        self.eq = equation

    def compute(

        self,

        model,

        points

    ):

        f = self.eq.residual(

            model,

            points["x_f"],

            points["t_f"]

        )

        physics_loss = torch.mean(f ** 2)

        u_ic = model(

            points["x_ic"],

            points["t_ic"]

        )

        ic_loss = torch.mean(

            (

                u_ic

                -

                points["u_ic"]

            ) ** 2

        )

        u_left = model(

            points["x_left"],

            points["t_bc"]

        )

        left_loss = torch.mean(

            (

                u_left

                -

                points["u_left"]

            ) ** 2

        )

        u_right = model(

            points["x_right"],

            points["t_bc"]

        )

        right_loss = torch.mean(

            (

                u_right

                -

                points["u_right"]

            ) ** 2

        )

        total = (

            physics_loss

            +

            ic_loss

            +

            left_loss

            +

            right_loss

        )

        return total