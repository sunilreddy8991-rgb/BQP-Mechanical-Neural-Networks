import time
import torch

from src.physics.qpinn_engine import QPINNEngine
from src.physics.qpinn_losses import QPINNLoss


class QAPINNTrainer:

    def __init__(

        self,

        model,

        learning_rate=0.001,

        epochs=200

    ):

        self.model = model

        self.epochs = epochs

        self.optimizer = torch.optim.Adam(

            self.model.parameters(),

            lr=learning_rate

        )

        self.engine = QPINNEngine(

            self.model

        )

        self.loss = QPINNLoss(

            self.engine

        )

    def train(self, points):

        import time

        total_history = []
        physics_history = []
        boundary_history = []
        initial_history = []

        start = time.time()

        # ===== Development Fast Mode =====
        self.epochs = 10

        for epoch in range(self.epochs):

            self.optimizer.zero_grad()

            losses = self.loss.compute(points)

            losses["total"].backward()

            self.optimizer.step()

            total_history.append(losses["total"].item())
            physics_history.append(losses["physics"].item())
            boundary_history.append(losses["boundary"].item())
            initial_history.append(losses["initial"].item())

            print(f"Epoch {epoch+1}/{self.epochs}")

        end = time.time()

        return {

            "loss_history": total_history,

            "physics_loss": physics_history,

            "boundary_loss": boundary_history,

            "initial_loss": initial_history,

            "training_time": end - start,

            "final_loss": total_history[-1]

        }