import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np

class ProteinCNN(nn.Module):
    """
    1D Convolutional Neural Network for Protein Secondary Structure Prediction (SSP)
    Based on sliding windows of 15 residues and 3-class classification (C, E, H).
    """
    def __init__(self, input_len=15, num_amino_acids=20, num_classes=3, num_filters=64, kernel_size=3):
        super(ProteinCNN, self).__init__()
        
        # 1D Convolutional Layer
        # input_channels = num_amino_acids (20)
        # kernel_size = 3 (captures short-range structural motifs)
        self.conv1 = nn.Conv1d(in_channels=num_amino_acids, 
                               out_channels=num_filters, 
                               kernel_size=kernel_size, 
                               padding=(kernel_size - 1) // 2)
        
        # Fully Connected layers
        # Global Max Pooling will produce a vector of size 'num_filters'
        self.fc1 = nn.Linear(num_filters, 128)
        self.fc2 = nn.Linear(128, num_classes)
        
        self.relu = nn.ReLU()
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):
        # x shape: (batch_size, sequence_length=15, num_features=20)
        # Conv1d expects (batch_size, channels, length)
        x = x.transpose(1, 2) 
        
        # Conv block
        x = self.conv1(x)
        x = self.relu(x)
        
        # Global Max Pooling (aggregation across the sequence dimension)
        # max over the last dimension (length=15)
        x = F.adaptive_max_pool1d(x, 1).squeeze(2)
        
        # Dense integration
        x = self.fc1(x)
        x = self.relu(x)
        
        # Final classification
        logits = self.fc2(x)
        probs = self.softmax(logits)
        
        return probs

def encode_sequence(sequence, window_size=15):
    """
    One-hot encodes a protein sequence and prepares sliding windows.
    Standard 20 amino acids.
    """
    amino_acids = 'ACDEFGHIKLMNPQRSTVWY'
    aa_to_idx = {aa: i for i, aa in enumerate(amino_acids)}
    
    # Simple one-hot encoding
    encoded_seq = []
    for aa in sequence:
        vec = [0.0] * 20
        if aa in aa_to_idx:
            vec[aa_to_idx[aa]] = 1.0
        encoded_seq.append(vec)
    
    encoded_seq = np.array(encoded_seq)
    
    # Sliding windows
    windows = []
    # Padding with zeros for sequences shorter than window_size if needed,
    # or just sliding if long enough. Assuming long enough here.
    if len(encoded_seq) < window_size:
        # Padding
        pad_size = window_size - len(encoded_seq)
        encoded_seq = np.pad(encoded_seq, ((0, pad_size), (0, 0)), mode='constant')
        windows.append(encoded_seq)
    else:
        for i in range(len(encoded_seq) - window_size + 1):
            windows.append(encoded_seq[i:i + window_size])
            
    return torch.tensor(np.array(windows), dtype=torch.float32)

def main():
    # Example Usage
    print("Initializing Protein 1D-CNN Model...")
    model = ProteinCNN()
    
    # Sample Protein Sequence Fragment
    sample_seq = "MVLSPADKTNVKAAW" # 15 residues
    input_tensor = encode_sequence(sample_seq) # Shape: (1, 15, 20)
    
    print(f"Input Tensor Shape: {input_tensor.shape}")
    
    # Forward Pass
    model.eval()
    with torch.no_grad():
        output = model(input_tensor)
        
    print("\nPrediction Probabilities [Coil (C), Beta-sheet (E), Alpha-Helix (H)]:")
    print(output.numpy())
    
    # Interpretability Note (SHAP)
    print("\n--- Interpretability (SHAP-based Attribution) ---")
    print("The model is designed for SHAP attribution.")
    print("Each input feature (15 positions x 20 identity) can be assigned a contribution score.")
    print("Feature s1...s15 represent the localized structural context for the central residue prediction.")

if __name__ == "__main__":
    main()
