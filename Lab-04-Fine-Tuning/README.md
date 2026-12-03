# Lab 04 – Fine-Tuning an LLM using LoRA/QLoRA

## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Laboratory:** Lab 04 – Fine-Tuning an LLM using LoRA/QLoRA

## 2. Objective

The objective of this practical was to fine-tune a pre-trained instruction language model using Parameter-Efficient Fine-Tuning (PEFT) with LoRA and evaluate its responses using a small instruction dataset.

## 3. Tasks and Implementation

### 3.1 Installing Libraries and Checking Hardware

Installed the required Python libraries, including Transformers, PEFT, Datasets and Accelerate. Checked the PyTorch version and GPU availability.

**Environment:**
- PyTorch: 2.15.0+cpu
- CUDA: Not available
- Computation device: CPU

### 3.2 Selecting a Pre-trained Instruction Model

Selected `HuggingFaceTB/SmolLM2-360M-Instruct`.

Loaded the model and its tokenizer using the Hugging Face Transformers library. The model weights and tokenizer loaded successfully.

### 3.3 Preparing the Instruction Dataset

Created a small question-and-answer dataset containing 30 examples related to computer shop customer support.

The examples covered products, repairs, payments, warranties and technical support.

### 3.4 Configuring LoRA

Applied LoRA using the PEFT library.

**Configuration:**
- Rank (r): 8
- LoRA alpha: 16
- Dropout: 0.05
- Target modules: `q_proj`, `v_proj`
- Task type: Causal Language Modelling

The model contained 362,640,320 total parameters, with 819,200 trainable parameters (approximately 0.2259%).

### 3.5 Training the Model

Configured the supervised fine-tuning trainer and trained the model using the prepared instruction dataset.

**Training results:**
- Epochs: 1
- Training steps: 8
- Training loss: 2.8400
- Training status: Completed successfully

### 3.6 Saving the Fine-Tuned Model

Saved the trained LoRA adapter and tokenizer in:

`results/lora_adapter/`

### 3.7 Comparing the Original and Fine-Tuned Models

Tested both models using the same three questions about computer shop services and products.

The generated responses were compared to examine whether fine-tuning improved domain-specific answers.

## 4. Results and Evidence

| Measurement | Result |
|---|---|
| Pre-trained model | SmolLM2-360M-Instruct |
| Training examples | 30 |
| Training epochs | 1 |
| Training steps | 8 |
| Training loss | 2.8400 |
| Trainable parameters | 819,200 |
| Trainable parameter percentage | 0.2259% |
| Model saving | Successful |

**Evidence:**
- `Lab04_Fine_Tuning.ipynb` contains the implementation and executed outputs.
- The notebook includes model loading, dataset preparation, LoRA configuration, training, saving and model comparison.
- The trained adapter is stored in `results/lora_adapter/`.

## 5. Observations

- The pre-trained SmolLM2 model and tokenizer loaded successfully.
- CUDA was unavailable, so CPU computation was used.
- The instruction dataset was successfully created with 30 question-and-answer pairs.
- LoRA reduced the number of trainable parameters to approximately 0.2259% of the total model parameters.
- Fine-tuning completed successfully with a training loss of approximately 2.8400.
- The original and fine-tuned models produced mostly general responses during the comparison.
- No clear improvement in domain-specific response quality was observed in the tested examples.
- The small dataset and limited training steps may have contributed to this limitation.

### Challenges and Fixes

| Challenge | Action / Resolution |
|---|---|
| CUDA was unavailable | Used CPU-compatible model loading and training. |
| Windows PATH warnings appeared during package installation | Installation completed and the required libraries were imported successfully. |
| Hugging Face cache displayed a Windows symlink warning | Model loading completed successfully despite the warning. |

## 6. Learning Outcomes

Through this practical, I learned:

- How to check hardware availability using PyTorch.
- How to load a pre-trained instruction model and tokenizer.
- How to prepare a question-and-answer dataset.
- How Parameter-Efficient Fine-Tuning works.
- How to configure LoRA using the PEFT library.
- How to fine-tune a language model using supervised training.
- How to save a fine-tuned LoRA adapter.
- How to compare original and fine-tuned model responses.
- The limitations of fine-tuning with a small dataset and limited training steps.

## 7. Conclusion

This practical demonstrated the process of fine-tuning a pre-trained language model using LoRA. The model was successfully trained and its adapter was saved. However, the comparison did not show a clear improvement in domain-specific responses. Further experimentation with a larger and more diverse dataset, additional training and systematic evaluation would be required to improve performance.

## 8. Files

- `Lab04_Fine_Tuning.ipynb` – Practical implementation and outputs.
- `results/lora_adapter/` – Saved LoRA adapter and tokenizer.
- `README.md` – Laboratory documentation.
