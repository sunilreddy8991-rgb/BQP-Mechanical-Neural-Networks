import torch


class QuantumMetrics:

    @staticmethod
    def parameter_count(model):

        return sum(

            p.numel()

            for p in model.parameters()

            if p.requires_grad

        )

    @staticmethod
    def trainable_layers(model):

        count = 0

        for _ in model.parameters():

            count += 1

        return count

    @staticmethod
    def memory_usage(model):

        total = 0

        for p in model.parameters():

            total += (

                p.numel()

                *

                p.element_size()

            )

        return total / (1024 ** 2)

    @staticmethod
    def model_size(model):

        return QuantumMetrics.memory_usage(model)