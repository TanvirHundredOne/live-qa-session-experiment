Questions and Answers During the Video
1. What is FAISS?
**Question**




- **Speaker:** Audience member

- **Start:** [00:17:49](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1069s)

- **End:** [00:17:52](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1072s)

- **Question:** What is it? What is FAISS?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:17:53](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1073s)

- **End:** [00:18:09](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1089s)

- **Addresses:** Definition of FAISS

- **Answer:** FAISS is an open-source library from Facebook AI Research for similarity search. It provides off-the-shelf approximate nearest neighbor (ANN) algorithms.



**Answer status:** Fully answered



2. Is there benchmarking for RAG hallucination reduction?
**Question**




- **Speaker:** Audience member

- **Start:** [00:22:01](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1321s)

- **End:** [00:22:15](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1335s)

- **Question:** Has there been any work benchmarking how much less hallucination RAG incurs over a closed-book question-answering system?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:22:17](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1337s)

- **End:** [00:22:33](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1353s)

- **Addresses:** Existence of benchmarking studies on RAG hallucination

- **Answer:** Yes, there is a paper from 2021 specifically addressing that retrieval augmentation reduces hallucination.



**Answer status:** Fully answered



3. What parameters are being updated?
**Question**




- **Speaker:** Audience member

- **Start:** [00:26:48](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1608s)

- **End:** [00:26:50](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1610s)

- **Question:** What parameters are you changing?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:26:51](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1611s)

- **End:** [00:27:01](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=1621s)

- **Addresses:** Parameters updated in the retriever

- **Answer:** In the retriever, you are updating the encoder for the dense representations.



**Answer status:** Fully answered



4. Are the documents the same in training and test?
**Question**




- **Speaker:** Audience member

- **Start:** [00:45:21](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2721s)

- **End:** [00:45:28](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2728s)

- **Question:** Are the documents in the training step same as... [the test set]?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:45:30](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2730s)

- **End:** [00:46:04](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2764s)

- **Addresses:** Overlap of training and test document sets

- **Answer:** They can be different. Experiments, such as those in Atlas, have shown that swapping index sources is possible and generally, a bigger index increases the likelihood of finding the right information to make a correct prediction.



**Answer status:** Fully answered



5. Thoughts on architectural changes for RAG-specific generators?
**Question**




- **Speaker:** Audience member

- **Start:** [00:46:07](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2767s)

- **End:** [00:47:08](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2828s)

- **Question:** What are your thoughts on designing a generator specifically for RAG, leveraging recent changes like sliding window attention or grouped-query attention, perhaps by adapting a model like Mistral 7B to be better for RAG?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:47:09](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2829s)

- **End:** [00:48:38](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=2918s)

- **Addresses:** Designing generators for RAG and potential architectural improvements

- **Answer:** Douwe Kiela notes that while sliding window attention is efficient, the primary benefit of such models often comes from training data size. He discusses the approach taken by the Retro paper using chunk cross-attention and agrees that architectural changes to integrate retrieved information better are a valid direction for research.



**Answer status:** Fully answered



6. Do we need to update the document encoder?
**Question**




- **Speaker:** Audience member

- **Start:** [00:51:14](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3074s)

- **End:** [00:51:33](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3093s)

- **Question:** I am wondering what cases really need to update [the document encoder] or anyway update those?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:51:34](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3094s)

- **End:** [00:52:17](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3137s)

- **Addresses:** Necessity of updating document encoders

- **Answer:** For specific, knowledge-intensive tasks with pre-trained systems like DPR, updating only the query encoder may suffice. However, for general language modeling tasks, such as those in Retro, updating the document encoder is likely necessary to scale effectively.



**Answer status:** Fully answered



7. Can long-context LLMs replace RAG?
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:20](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3200s)

- **End:** [00:54:23](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3263s)

- **Question:** Can you compare RAG versus long-context LLM efforts? Could long context windows replace RAG?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [00:54:25](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3265s)

- **End:** [00:55:35](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3335s)

- **Addresses:** RAG vs. long-context language models

- **Answer:** RAG is more efficient because it uses non-parametric memory rather than reading irrelevant content through a large context window. He notes that even long-context literature often relies on sparse attention mechanisms, effectively mimicking a non-parametric retrieval problem.



**Answer status:** Fully answered



8. Can we treat retrieval optimization as a Reinforcement Learning problem?
**Question**




- **Speaker:** Audience member

- **Start:** [00:59:44](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3584s)

- **End:** [01:00:05](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3605s)

- **Question:** Is there work on treating [retrieval] as an RL problem, specifically for the purpose of tuning the retriever against the generative model's output?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela

- **Start:** [01:00:06](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3606s)

- **End:** [01:00:46](https://www.youtube.com/watch?v=mE7IDf2SmJg&t=3646s)

- **Addresses:** Using Reinforcement Learning for retriever training

- **Answer:** Yes, there has been work, but using reinforcement learning for this can be high-variance and finicky. He suggests that the Replug solution is more elegant because it leverages the signal from the language model more directly.



**Answer status:** Fully answered