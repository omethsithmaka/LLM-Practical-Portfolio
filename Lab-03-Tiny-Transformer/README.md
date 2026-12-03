# Lab 03 – Developing a Tiny Transformer Language Model

## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Lab:** 03 – Tiny Transformer Language Model

## 2. Objective

The objective of this laboratory was to understand the basic architecture and working principles of a Transformer language model by building and training a small model using PyTorch and the TinyStories dataset.

## 3. Tasks and Implementation

The following practical activities were completed:

- Installed and imported the required Python libraries, including PyTorch, Pandas, Matplotlib and Hugging Face Datasets.
- Loaded the TinyStories dataset from Hugging Face.
- Explored sample stories and analysed story lengths.
- Created a word-level vocabulary using the most frequent words.
- Tokenized text and converted words into numerical token IDs.
- Prepared input and target sequences for next-token prediction.
- Implemented a small Transformer model using PyTorch.
- Initialized and trained the model for three epochs.
- Evaluated next-token prediction accuracy.
- Generated a short story using the trained model.

## 4. Model Architecture

A small Transformer language model was implemented using PyTorch.

The model included:
- Token embeddings
- Positional embeddings
- Transformer encoder layers
- Causal attention masking
- Layer normalization
- Linear output layer

**Model configuration:**
- Embedding dimension: 64
- Attention heads: 4
- Transformer layers: 2
- Maximum sequence length: 64
- Vocabulary size: 10,002
- Total parameters: 1,361,426

## 5. Results and Evidence

The practical implementation produced the following results:

| Measurement | Result |
|---|---:|
| Training stories analysed | 1,000 |
| Average story length | 183.8 words |
| Vocabulary size | 10,002 |
| Training epochs | 3 |
| Initial training loss | 7.3872 |
| Final training loss | 5.4590 |
| Training next-token accuracy | 19.57% |
| Validation stories evaluated | 200 |
| Validation loss | 4.9258 |
| Validation perplexity | 137.7938 |
| Hyperparameter experiment | Compared configurations with 2 and 4 attention heads |
| Model saving | Model weights and configuration saved successfully |

The training loss decreased over the three epochs, showing that the model learned patterns from the training data.

The model also generated text from the prompt "one day". However, the generated story contained repeated words and sentences.

**Evidence:** The Jupyter Notebook `Lab03_Tiny_Transformer.ipynb` contains the implementation, code outputs and generated text.

## 6. Observations

- The TinyStories dataset was successfully loaded from Hugging Face.
- Text preprocessing and tokenization converted stories into numerical sequences.
- The Transformer architecture was successfully defined and initialized.
- Training loss decreased from 7.3872 to 5.4590.
- The training next-token prediction accuracy was 19.57%.
- The generated text demonstrated basic language generation but lacked full coherence.

These results indicate that the small Transformer learned some basic language patterns. However, further training and improvements are needed to produce more coherent stories.
The validation evaluation on 200 stories produced a validation loss of 4.9258 and a perplexity of 137.7938. The loss curve visualised the training loss across three epochs and the final validation loss. The hyperparameter experiment compared model configurations using 2 and 4 attention heads. Model weights and configuration were saved successfully.

## 7. Learning Outcomes

Through this laboratory, I learned:

- How to load and explore a text dataset using Hugging Face.
- How to create a word-level vocabulary and tokenize text.
- How Transformer architecture works at a basic level.
- How to prepare sequences for next-token prediction.
- How to build and train a small Transformer model using PyTorch.
- How to evaluate model performance.
- How to generate text using a trained language model.
- The limitations of small language models.
- - How to evaluate a Transformer language model using validation loss and perplexity.
- How to compare model configurations and save trained model parameters.

## 8. Conclusion

This laboratory provided practical experience in developing a small Transformer language model using PyTorch and the TinyStories dataset. The model was successfully implemented and trained for three epochs. Although it generated text from a given prompt, the output contained repetition and lacked full coherence. Overall, this practical improved my understanding of Transformer architecture, tokenization, model training and text generation.
