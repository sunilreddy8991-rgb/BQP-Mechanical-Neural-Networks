import time
import torch

from src.physics.pinn_engine import PINNEngine
from src.physics.pinn_losses import PINNLoss


class PINNTrainer:

    def __init__(
        self,
        model,
        learning_rate=0.001,
        epochs=2000
    ):

        self.model = model

        self.epochs = epochs

        self.optimizer = torch.optim.Adam(

            self.model.parameters(),

            lr=learning_rate

        )

        self.engine = PINNEngine(

            self.model

        )

        self.loss = PINNLoss(

            self.engine

        )

    def train(
        self,
        points
    ):

        history = []

        physics = []

        boundary = []

        initial = []

        start = time.time()

        for epoch in range(self.epochs):

            self.optimizer.zero_grad()

            losses = self.loss.compute(

                points

            )

            losses["total"].backward()

            self.optimizer.step()

            history.append(

                losses["total"].item()

            )

            physics.append(

                losses["physics"].item()

            )

            boundary.append(

                losses["boundary"].item()

            )

            initial.append(

                losses["initial"].item()

            )

            if epoch % 100 == 0:

                print(

                    epoch,

                    losses["total"].item()

                )

        return {

            "loss_history": history,

            "physics_loss": physics,

            "boundary_loss": boundary,

            "initial_loss": initial,

            "training_time": time.time() - start,

            "final_loss": history[-1]

        }