# Final Reflection – PUSL3205

## 1. Introduction

This practical portfolio documents my learning and practical activities throughout the PUSL3205 – Large Language Models and Generative AI module. It includes practical work on machine learning, generative AI applications, Transformer models, fine-tuning, Retrieval-Augmented Generation (RAG), and AI agents.

Through these activities, I gained hands-on experience in implementing, testing, evaluating, and documenting different AI techniques and applications.

## 2. Skills and Knowledge Gained

Through the laboratory activities, I developed practical knowledge and skills in:

- Text preprocessing and sentiment classification using machine learning techniques.
- Understanding the applications and limitations of Large Language Models in everyday life.
- Building a basic Transformer language model using PyTorch.
- Fine-tuning a pre-trained language model using Low-Rank Adaptation (LoRA).
- Developing a document-based question-answering system using Retrieval-Augmented Generation.
- Processing PDF documents and storing vector embeddings using ChromaDB.
- Connecting locally running language models through Ollama.
- Building tool-using AI agents with calculator functionality.
- Using SQLite to store and retrieve information through an AI agent.
- Integrating document retrieval, memory, and calculation capabilities into an AI agent.
- Evaluating model outputs and identifying limitations.

## 3. Challenges and Problem Solving

During the practical activities, I encountered several challenges, including limited computational resources, model training time, dependency installation issues, dataset preparation, and limitations in generated responses.

During the fine-tuning practical, GPU acceleration was unavailable, so the experiment was performed using CPU resources. This increased the training time.

During the RAG practical, some questions produced irrelevant or incomplete answers, while some Sinhala responses lacked clarity and repeated information. These limitations were recorded for further improvement.

During the AI Agents practical, I also encountered dependency and environment configuration issues while integrating the calculator, SQLite memory, and RAG components. I addressed implementation issues by reviewing the code, installing the required libraries, correcting errors, and testing the components individually.

These experiences helped me understand the importance of debugging, dependency management, and systematic testing when developing AI applications.

## 4. Critical Reflection

The practical activities helped me understand that building an AI application involves more than simply implementing a model. Data quality, model configuration, evaluation, computational resources, and the reliability of generated outputs are also important.

For example, the Tiny Transformer model showed decreasing training loss during training, but its generated stories were not always coherent. This demonstrated that a reduction in training loss does not necessarily guarantee high-quality generated text.

The fine-tuning experiment also did not demonstrate a clear improvement in all tested responses. This highlighted the importance of evaluating model performance using appropriate test questions rather than assuming that fine-tuning always improves output quality.

The RAG practical demonstrated how retrieving relevant information from documents can support question answering. However, some retrieval results were irrelevant or incomplete, showing that the quality of retrieved context directly affects the reliability of generated answers.

The AI Agents practical introduced me to tool-using agents and the integration of an Ollama language model with external tools. The calculator agent demonstrated how an AI system can use an external tool to perform calculations. The SQLite memory agent demonstrated how information can be stored and retrieved, while the RAG-powered agent demonstrated how an AI agent can retrieve information from an assessment document.

Combining these capabilities helped me understand how different tools and information sources can make AI agents more useful for practical tasks.

## 5. Future Improvements

In future projects, I would like to:

- Experiment with larger and more diverse datasets.
- Compare additional model architectures and configurations.
- Improve model evaluation using suitable metrics.
- Test AI systems with a wider range of questions and inputs.
- Improve document retrieval accuracy and response reliability.
- Explore better approaches for handling Sinhala and English responses.
- Improve the integration and reliability of AI agent tools.
- Consider ethical issues such as privacy, bias, and inaccurate generated outputs.

## 6. Conclusion

Overall, these practical activities improved my understanding of machine learning, Large Language Models, and generative AI systems. They provided valuable hands-on experience in implementing, testing, evaluating, and documenting AI applications.

The practical work also helped me understand the strengths and limitations of different AI approaches. I gained experience in building models, fine-tuning language models, developing RAG applications, and integrating external tools with AI agents.

These experiences have provided a useful foundation for developing more advanced and reliable AI applications in the future.
