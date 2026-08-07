from models.classical.pinn import PINN
from models.quantum.qpinn import QAPINN

from src.physics.burgers_equation import BurgersEquation
from src.physics.physics_loss import PhysicsLoss

from src.ai.train_pinn import PINNTrainer
from src.ai.train_qpinn import QAPINNTrainer


class DashboardController:

    def __init__(self):

        self.physics = BurgersEquation()

        self.points = self.physics.generate_training_points()

        self.loss_function = PhysicsLoss(self.physics)

    # ---------------------------------------------------------

    def load_classical_model(self):

        return PINN()

    # ---------------------------------------------------------

    def load_quantum_model(self, qubits=3):

        return QAPINN(
            n_qubits=qubits
        )

    # ---------------------------------------------------------

    def train_classical(

        self,

        epochs=2000,

        lr=0.001

    ):

        model = self.load_classical_model()

        trainer = PINNTrainer(

            model=model,

            learning_rate=lr,

            epochs=epochs

        )

        results = trainer.train(

            self.points

        )

        return model, results

    # ---------------------------------------------------------

    def train_quantum(

        self,

        epochs=200,

        lr=0.001,

        qubits=3

    ):

        model = self.load_quantum_model(

            qubits=qubits

        )

        trainer = QAPINNTrainer(

            model=model,

            learning_rate=lr,

            epochs=epochs

        )

        # -------- FAST DEVELOPMENT MODE --------

        fast_points = {}

        for key, value in self.points.items():

            if hasattr(value, "__getitem__"):

                fast_points[key] = value[:64]

            else:

                fast_points[key] = value

        # --------------------------------------

        results = trainer.train(

            fast_points

        )

        return model, results

    # ---------------------------------------------------------

    def get_training_points(self):

        return self.points