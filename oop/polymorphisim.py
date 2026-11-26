class Trainer:
    def train(self, model): raise NotImplementedError

class SGDTrainer(Trainer):
    def train(self, model): return f"Training {model} with SGD"

class AdamTrainer(Trainer):
    def train(self, model): return f"Training {model} with Adam"

for t in [SGDTrainer(), AdamTrainer()]:
    print(t.train("ResNet"))