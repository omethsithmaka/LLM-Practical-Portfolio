# Lab 03 – Developing a Tiny Transformer Language Model

## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Lab:** 03 – Tiny Transformer Language Model

## 2. Objective

The objective of this laboratory was to understand the architecture and working principles of a Transformer language model by building and training a small model using PyTorch and the TinyStories dataset.

## 3. Tasks and Implementation

The following tasks were completed:

- Loaded and explored the TinyStories dataset from Hugging Face.
- Examined sample stories and text lengths.
- Created a simple word-level tokenizer.
- Converted text into numerical token sequences.
- Prepared input and target sequences for language modelling.
- Implemented a Tiny Transformer model using PyTorch.
- Trained the model for three epochs.
- Generated a short story using the trained model.
- Evaluated the model using validation loss and perplexity.
- Conducted a small hyperparameter configuration comparison.

### Model Configuration

| Parameter | Value |
|---|---|
| Embedding dimension | 64 |
| Attention heads | 4 |
| Transformer layers | 2 |
| Feedforward dimension | 128 |
| Training epochs | 3 |
| Vocabulary size | 10,002 |

## 4. Results and Evidence

### Training Results

| Epoch | Training Loss |
|---|---:|
| 1 | 7.3872 |
| 2 | 5.8557 |
| 3 | 5.4590 |

The training loss decreased over the three epochs.

### Validation Results

- Validation samples used: 200
- Validation loss: 4.9080
- Perplexity: 135.3633

A training and validation loss graph was generated to visualize the results. The validation loss was calculated after training, so the same validation value is displayed across the three epochs.

### Hyperparameter Experiment

The original configuration was compared with a smaller configuration:

- Original: 4 attention heads and 2 Transformer layers.
- Smaller: 2 attention heads and 1 Transformer layer.

The experiment compared model parameter counts. A separate training performance comparison was not conducted.

## 5. Observations

- The training loss decreased during training.
- The model successfully processed text and generated a short story.
- Generated stories contained some repeated words and lacked full coherence.
- The validation loss was 4.9080.
- The perplexity value was 135.3633.
- The model has limitations due to its small training setup and limited training duration.
- Further hyperparameter experiments may improve performance.

## 6. Errors and Fixes

| Issue encountered | Action taken |
|---|---|
| Dataset variable was not defined | Re-ran the dataset loading cell |
| `sample_stories` was not defined | Re-ran the text preparation cell |
| `TensorDataset` was not defined | Imported `TensorDataset` and `DataLoader` |
| Model variable was not defined | Re-ran the model initialization and training cells |

## 7. Learning Outcomes

Through this practical, I learned:

- How to load and explore a text dataset.
- How word-level tokenization works.
- How to prepare input and target sequences.
- How Transformer encoder layers and attention heads work.
- How to train a language model using PyTorch.
- How to evaluate a model using validation loss and perplexity.
- How to visualize training results using Matplotlib.
- How model configurations affect parameter counts.

## 8. Conclusion

This practical provided hands-on experience in developing a small Transformer language model using PyTorch and TinyStories. The model was successfully trained and evaluated using validation data. Although the generated stories were not fully coherent, the practical improved my understanding of Transformer architecture, tokenization, model training, and evaluation.

## 9. Repository Files

- `Lab03_Tiny_Transformer.ipynb` – Complete practical notebook, implementation, outputs and evaluation.
- `README.md` – Laboratory documentation.
- `config.json` – Model configuration file.
- `tiny_transformer.pth` – Saved model checkpoint.
