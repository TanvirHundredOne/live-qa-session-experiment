Questions and Answers During the Video
1. Linear network expressivity
**Question**




- **Speaker:** Presenter

- **Start:** [00:15:15](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=915s)

- **End:** [00:15:26](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=926s)

- **Question:** Why do they say that if it was linear, then I will be able to represent only linear functions?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [00:15:32](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=932s)

- **End:** [00:15:41](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=941s)

- **Addresses:** [00:15:15](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=915s)-[00:15:26](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=926s)

- **Answer:** The audience member explains that it is because the value at each node is a linear function of the values at previous nodes, so the entire network becomes a composition of linear functions.



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [00:15:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=943s)

- **End:** [00:16:22](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=982s)

- **Addresses:** [00:15:15](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=915s)-[00:15:26](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=926s)

- **Answer:** The presenter confirms the student's answer, noting that because the network is a composition of linear functions, the final output is also a linear function, effectively offering the same expressivity as a linear prediction model.



**Answer status:** Fully answered.



2. Universal approximation for smooth functions
**Question**




- **Speaker:** Presenter

- **Start:** [00:29:11](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=1751s)

- **End:** [00:29:15](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=1755s)

- **Question:** Why can neural networks approximate any table or function?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:31:07](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=1867s)

- **End:** [00:37:23](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2243s)

- **Addresses:** [00:29:11](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=1751s)-[00:29:15](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=1755s)

- **Answer:** The presenter details that for any continuous function, there exists a neural network (modeled as a linear combination of sigmoids) that can approximate that function with an arbitrarily small error as the number of nodes increases.



**Answer status:** Fully answered.



3. Influence of node count on approximation
**Question**




- **Speaker:** Presenter

- **Start:** [00:40:16](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2416s)

- **End:** [00:40:48](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2448s)

- **Question:** What is the relationship between the input dimension and the number of neurons needed for a good approximation?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:40:48](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2448s)

- **End:** [00:43:52](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2632s)

- **Addresses:** [00:40:16](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2416s)-[00:40:48](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=2448s)

- **Answer:** The presenter notes that for high-dimensional or complex functions, a very large number of neurons is required to get a small error constant, making the network size very large.



**Answer status:** Partially answered.



4. Subtracting sigmoids with negative weights
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:07](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=3787s)

- **End:** [01:03:12](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=3792s)

- **Question:** Is it possible to subtract sigmoids?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:03:13](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=3793s)

- **End:** [01:04:16](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=3856s)

- **Addresses:** [01:03:07](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=3787s)-[01:03:12](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=3792s)

- **Answer:** The presenter confirms it is possible if the weight associated with the edge is negative, allowing the output to be a linear combination (summing the product of weights and node values).



**Answer status:** Fully answered.



5. Adding infinite rectangles
**Question**




- **Speaker:** Presenter

- **Start:** [01:11:35](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4295s)

- **End:** [01:11:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4303s)

- **Question:** What is happening if I am summing two infinite rectangles?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:11:46](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4306s)

- **End:** [01:13:39](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4419s)

- **Addresses:** [01:11:35](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4295s)-[01:11:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4303s)

- **Answer:** The presenter explains that summing two infinite rectangles results in an area that does not yield the intended single shape, but rather creates unwanted additional parts that need to be removed.



**Answer status:** Fully answered.



6. Solving unwanted parts via thresholding
**Question**




- **Speaker:** Presenter

- **Start:** [01:13:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4423s)

- **End:** [01:14:48](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4488s)

- **Question:** What can I do to remove this unwanted part?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [01:14:49](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4489s)

- **End:** [01:14:55](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4495s)

- **Addresses:** [01:13:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4423s)-[01:14:48](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4488s)

- **Answer:** The audience member suggests subtracting the part.



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [01:15:04](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4504s)

- **End:** [01:16:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4603s)

- **Addresses:** [01:13:43](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4423s)-[01:14:48](https://www.youtube.com/watch?v=eO5IQViyNJQ&t=4488s)

- **Answer:** The presenter agrees, clarifying the goal is to threshold the output, which can be achieved using a sigmoid function with very large weights and biases to effectively create a step/thresholding function.



**Answer status:** Fully answered.