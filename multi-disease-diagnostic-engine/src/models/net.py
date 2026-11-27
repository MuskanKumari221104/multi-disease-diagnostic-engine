from torch import nn

class DiagnosticMLP(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        self.layers = nn.Sequential(nn.Linear(input_dim, 32), nn.ReLU(),
            nn.Dropout(0.15), nn.Linear(32, 16), nn.ReLU(), nn.Linear(16, 2))
    def forward(self, x):
        return self.layers(x)
