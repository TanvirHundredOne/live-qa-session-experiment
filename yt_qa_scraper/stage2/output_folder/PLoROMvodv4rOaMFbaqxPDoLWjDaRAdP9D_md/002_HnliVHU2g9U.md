Questions and Answers During the Video
1. Assignment one completion inquiry
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:00:15](https://www.youtube.com/watch?v=HnliVHU2g9U&t=15s)

- **End:** [00:00:17](https://www.youtube.com/watch?v=HnliVHU2g9U&t=17s)

- **Question:** Has everyone done assignment one?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:00:17](https://www.youtube.com/watch?v=HnliVHU2g9U&t=17s)

- **End:** [00:00:37](https://www.youtube.com/watch?v=HnliVHU2g9U&t=37s)

- **Addresses:** 1

- **Answer:** The professor notes that some students seem to be using their late days on assignment one, which he describes as the "easy onramp," and advises against using them there.



**Answer status:** Fully answered



2. Neural network computation inquiry
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:00:59](https://www.youtube.com/watch?v=HnliVHU2g9U&t=59s)

- **End:** [00:01:05](https://www.youtube.com/watch?v=HnliVHU2g9U&t=65s)

- **Question:** What do neural networks really compute and how do they compute it?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:01:06](https://www.youtube.com/watch?v=HnliVHU2g9U&t=66s)

- **End:** [00:01:08](https://www.youtube.com/watch?v=HnliVHU2g9U&t=68s)

- **Addresses:** 2

- **Answer:** The professor introduces the lecture's focus on the mathematical operations underlying neural networks.



**Answer status:** Fully answered



3. Activation function necessity
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:15:39](https://www.youtube.com/watch?v=HnliVHU2g9U&t=939s)

- **End:** [00:15:42](https://www.youtube.com/watch?v=HnliVHU2g9U&t=942s)

- **Question:** Why do we need nonlinearities?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:15:42](https://www.youtube.com/watch?v=HnliVHU2g9U&t=942s)

- **End:** [00:16:56](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1016s)

- **Addresses:** 3

- **Answer:** The professor explains that neural networks are for function approximation, and simple matrix multiplications represent linear transforms which compose into a single linear transform; therefore, nonlinearities are necessary to learn complex, nonlinear functions.



**Answer status:** Fully answered



4. Gradient calculation inquiry
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:17:25](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1045s)

- **End:** [00:17:32](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1052s)

- **Question:** How do we calculate the gradients for an arbitrary function?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:17:32](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1052s)

- **End:** [00:17:57](https://www.youtube.com/watch?v=HnliVHU2g9U&t=1077s)

- **Addresses:** 4

- **Answer:** He explains that this is done via the backpropagation algorithm, which automates the application of the chain rule in matrix calculus.



**Answer status:** Fully answered



5. Derivative shape convention
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:37:32](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2252s)

- **End:** [00:37:35](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2255s)

- **Question:** What does d/dw look like?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:37:51](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2271s)

- **End:** [00:39:48](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2388s)

- **Addresses:** 5

- **Answer:** He explains that while the mathematical Jacobian would be a row vector, for engineering convenience and to facilitate stochastic gradient descent, the gradient is reshaped into an N by M matrix to match the shape of the weight matrix W.



**Answer status:** Fully answered



6. Local gradient implementation
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:41:25](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2485s)

- **End:** [00:41:31](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2491s)

- **Question:** What is the derivative of a single weight?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:41:45](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2505s)

- **End:** [00:42:31](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2551s)

- **Addresses:** 6

- **Answer:** He details that a specific weight like w23 only influences the calculation of one output H2 and depends only on input X3, allowing the gradient to be derived via an outer product of the upstream gradient and the input signal.



**Answer status:** Fully answered



7. Numerical gradient checking utility
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:43:17](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2597s)

- **End:** [00:43:20](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2600s)

- **Question:** What shape should derivatives be?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:43:24](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2604s)

- **End:** [00:44:31](https://www.youtube.com/watch?v=HnliVHU2g9U&t=2671s)

- **Addresses:** 7

- **Answer:** He explains the conflict between the mathematical Jacobian form and the computational shape convention, clarifying that for the assignment, gradients must follow the shape convention of the parameters.



**Answer status:** Fully answered