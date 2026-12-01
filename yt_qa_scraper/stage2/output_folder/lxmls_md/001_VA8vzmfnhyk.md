Questions and Answers During the Video
1. Role of causality in AI systems
**Question**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [00:01:57](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=117s)

- **End:** [00:03:08](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=188s)

- **Question:** Is there anything that we can do to improve AI systems, specifically regarding explainability and fairness, or are we done? How do we know if a system is fair, and how can we ensure we are not reinforcing societal biases?



**Answer**


**Response segment 1**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [00:03:08](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=188s)

- **End:** [00:03:22](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=202s)

- **Addresses:** 1

- **Answer:** We need to incorporate reasoning about cause and effects into these systems to better understand and evaluate their mechanisms and potential biases.



**Answer status:** Fully answered



2. Clarification on graph edges
**Question**




- **Speaker:** Audience member

- **Start:** [00:41:38](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=2498s)

- **End:** [00:42:01](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=2521s)

- **Question:** There's a directed edge in the diagram; is there the same connection between X and Y and Y and X in the opposite direction?



**Answer**


**Response segment 1**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [00:42:01](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=2521s)

- **End:** [00:42:36](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=2556s)

- **Addresses:** 2

- **Answer:** The graph does not require only one path; you can have multiple paths, but there are no cycles. The connection is a common latent cause, not a bidirectional edge representing a cycle.



**Answer status:** Fully answered



3. Difference between models fit by neural networks
**Question**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [01:48:44](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6524s)

- **End:** [01:48:47](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6527s)

- **Question:** Any of you can tell me when this happens, that I have two different neural network models that fit the data equally well?



**Answer**


**Response segment 1**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [01:51:36](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6696s)

- **End:** [01:52:28](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6748s)

- **Addresses:** 3

- **Answer:** This happens because multiple models can yield high accuracy on the same observational distribution, yet represent different causal mechanisms; thus, without sufficient structural knowledge, one cannot uniquely identify the true causal model.



**Answer status:** Fully answered



4. Addressing identification problems with clusters
**Question**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [01:52:49](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6769s)

- **End:** [01:53:03](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6783s)

- **Question:** How can you actually get a causal map when you have uncertainty, or how do you deal with relaxing assumptions?



**Answer**


**Response segment 1**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [01:54:22](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=6862s)

- **End:** [01:57:34](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=7054s)

- **Addresses:** 4

- **Answer:** You can use clusters of variables to create macro-variables when you lack structural knowledge. You add an edge between clusters if at least one variable in the source cluster potentially affects a variable in the target cluster, effectively relaxing the model to account for uncertainty.



**Answer status:** Fully answered



5. Learning causal diagrams from data
**Question**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [02:01:04](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=7264s)

- **End:** [02:01:17](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=7277s)

- **Question:** Can we learn a causal diagram from observational data?



**Answer**


**Response segment 1**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [02:01:19](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=7279s)

- **End:** [02:02:12](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=7332s)

- **Addresses:** 5

- **Answer:** Not the true causal diagram. You can only learn an equivalence class that represents all models consistent with the observed data, typically using algorithms like the Fast Causal Inference (FCI) algorithm.



**Answer status:** Fully answered



6. Understanding the nature of the identification algorithm
**Question**




- **Speaker:** Audience member

- **Start:** [02:31:28](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=9088s)

- **End:** [02:31:53](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=9113s)

- **Question:** Is the algorithm that creates the partial ancestor graphs (PAGs) searching a huge search space of all possible models?



**Answer**


**Response segment 1**




- **Speaker:** Adèle Ribeiro (Presenter)

- **Start:** [02:34:38](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=9278s)

- **End:** [02:35:05](https://www.youtube.com/watch?v=VA8vzmfnhyk&t=9305s)

- **Addresses:** 6

- **Answer:** The presenter notes that the data itself—which includes a mix of observations and interventions—provides information about the underlying causal structure, but the algorithm primarily focuses on learning invariances rather than exhaustive searching.



**Answer status:** Fully answered