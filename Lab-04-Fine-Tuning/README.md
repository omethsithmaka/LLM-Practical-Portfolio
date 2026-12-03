# Lab 04 – Fine-Tuning an LLM using LoRA/QLoRA

## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Laboratory:** Lab 04 – Fine-Tuning an LLM using LoRA/QLoRA

## 2. Objective

The objective of this practical was to fine-tune a pre-trained instruction language model using Parameter-Efficient Fine-Tuning (PEFT) with LoRA and evaluate its responses using a small instruction dataset.

## 3. Tasks and Implementation

### 3.1 Installing Libraries and Checking Hardware

Installed and imported the required libraries, including PyTorch, Transformers, PEFT, Datasets and Accelerate. Checked the available hardware.

**Environment:**
- PyTorch: 2.15.0+cpu
- CUDA: Not available
- Computation device: CPU
- Transformers: 5.25.1
- PEFT: 0.22.0

### 3.2 Selecting a Pre-trained Instruction Model

Selected `HuggingFaceTB/SmolLM2-360M-Instruct`.

Loaded the pre-trained tokenizer and model using the Hugging Face Transformers library. Both loaded successfully and the model was configured to run on the CPU.

### 3.3 Preparing the Instruction Dataset

Created a small question-and-answer dataset containing 30 examples related to computer shop customer support.

The examples covered products, repairs, payments, warranties and technical support.

### 3.4 Configuring LoRA

Configured LoRA using the PEFT library.

- Rank (r): 8
- LoRA alpha: 16
- LoRA dropout: 0.05
- Target modules: `q_proj`, `v_proj`
- Task type: Causal Language Modelling

The model contained 362,640,320 total parameters, while 819,200 parameters were trainable (approximately 0.2259%).

### 3.5 Configuring the Training Process

Prepared the instruction dataset for supervised fine-tuning and configured the SFTTrainer with the selected LoRA model and training settings.

### 3.6 Training the Model

Trained the model using the prepared dataset. The training process completed successfully.

**Training results:**
- Epochs: 1
- Training steps: 8
- Training loss: 2.84003097991562
- Training status: Completed successfully

### 3.7 Saving the Fine-Tuned Model

Saved the fine-tuned LoRA adapter and tokenizer files in the results directory.

### 3.8 Comparing Original and Fine-Tuned Models

Tested the original and fine-tuned models using customer-support questions.

The comparison showed that the fine-tuned model did not demonstrate a clear improvement in the tested responses. This may be due to the small dataset and limited training steps.

## 4. Observations

- The pre-trained SmolLM2-360M-Instruct model and tokenizer loaded successfully.
- CUDA was unavailable, so CPU was used for computation.
- The 30 question-and-answer examples were prepared successfully.
- LoRA reduced the number of trainable parameters to approximately 0.2259% of the total parameters.
- Fine-tuning completed successfully with a training loss of approximately 2.84.
- The adapter was saved successfully.
- The original and fine-tuned model responses did not show a clear performance improvement.

## 5. Errors and Fixes

| Issue encountered | Action taken |
|---|---|
| CUDA was unavailable | Used CPU-compatible model loading and training settings |
| Hugging Face Hub authentication warning | Continued with unauthenticated access because the model was publicly accessible |
| Windows symlink warning | Continued loading; model weights downloaded successfully |
| `trl` command-line PATH warning | Continued using the installed Python package in the notebook |

## 6. Learning Outcomes

Through this practical, I learned:

- How to check hardware availability using PyTorch.
- How to load a pre-trained instruction model and tokenizer.
- How to prepare a question-and-answer instruction dataset.
- How Parameter-Efficient Fine-Tuning works.
- How to configure LoRA using the PEFT library.
- How to fine-tune a language model using supervised training.
- How to save a fine-tuned LoRA adapter.
- How to compare original and fine-tuned model responses.
- The limitations of fine-tuning with a small dataset and limited training steps.

## 7. Conclusion

This practical demonstrated the process of fine-tuning a pre-trained language model using LoRA. The model was successfully loaded, trained and saved. However, the comparison did not show a clear improvement in domain-specific responses. Further experiments with a larger and more diverse dataset, additional training and systematic evaluation would be required to improve performance.

## 8. Repository Files

- `Lab04_Fine_Tuning.ipynb` – Practical implementation, code and outputs.
- `lora_adapter/` – Saved LoRA adapter files.
- `checkpoint-8/` – Training checkpoint.
- `RESULTS_README.md` – Model card generated during training.
- `README.md` – Laboratory documentation.
