import torch


class PINNLoss:

    def __init__(
        self,
        engine
    ):

        self.engine = engine

    def compute(
        self,
        points
    ):

        model = self.engine.model

        residual = self.engine.residual(

            points["x_f"],

            points["t_f"]

        )

        physics_loss = torch.mean(

            residual ** 2

        )

        prediction = model(

            points["x_ic"],

            points["t_ic"]

        )

        initial_loss = torch.mean(

            (

                prediction

                -

                points["u_ic"]

            ) ** 2

        )

        left = model(

            points["x_left"],

            points["t_bc"]

        )

        right = model(

            points["x_right"],

            points["t_bc"]

        )

        boundary_loss = (

            torch.mean(

                (

                    left

                    -

                    points["u_left"]

                ) ** 2

            )

            +

            torch.mean(

                (

                    right

                    -

                    points["u_right"]

                ) ** 2

            )

        )

        total = (

            physics_loss

            +

            boundary_loss

            +

            initial_loss

        )

        return {

            "total": total,

            "physics": physics_loss,

            "boundary": boundary_loss,

            "initial": initial_loss

        }