Questions and Answers During the Video
1. Optimal optimization method for the primal problem
**Question**




- **Speaker:** Presenter

- **Start:** [00:00:54](https://www.youtube.com/watch?v=kruCZcxn-5E&t=54s)

- **End:** [00:00:57](https://www.youtube.com/watch?v=kruCZcxn-5E&t=57s)

- **Question:** What's the best way to optimize this problem?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:01:16](https://www.youtube.com/watch?v=kruCZcxn-5E&t=76s)

- **End:** [00:01:34](https://www.youtube.com/watch?v=kruCZcxn-5E&t=94s)

- **Addresses:** The optimization method for the primal problem.

- **Answer:** A natural approach is to use Stochastic Gradient Descent (SGD), which is often more efficient than standard gradient descent when the number of data points (big N) is large.



**Answer status:** Fully answered



2. Meaning of closed-form solution for a single coordinate
**Question**




- **Speaker:** Presenter

- **Start:** [00:03:46](https://www.youtube.com/watch?v=kruCZcxn-5E&t=226s)

- **End:** [00:03:50](https://www.youtube.com/watch?v=kruCZcxn-5E&t=230s)

- **Question:** What does this [showing that there is a closed-form solution when focusing on one coordinate] mean?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:03:50](https://www.youtube.com/watch?v=kruCZcxn-5E&t=230s)

- **End:** [00:04:37](https://www.youtube.com/watch?v=kruCZcxn-5E&t=277s)

- **Addresses:** The concept of picking a coordinate and solving the 1D maximization problem.

- **Answer:** It means picking a coordinate 𝑛 randomly, and finding the maximum (argmax) of the function 𝑓 restricted to that coordinate, which is a 1D constrained problem that has a closed-form solution.



**Answer status:** Fully answered



3. Comparison of optimization performance
**Question**




- **Speaker:** Presenter

- **Start:** [00:05:49](https://www.youtube.com/watch?v=kruCZcxn-5E&t=349s)

- **End:** [00:06:02](https://www.youtube.com/watch?v=kruCZcxn-5E&t=362s)

- **Question:** Is SGD faster or is coordinate ascent faster in comparing the objective values of [the primal and dual] in the two cases?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:06:04](https://www.youtube.com/watch?v=kruCZcxn-5E&t=364s)

- **End:** [00:06:04](https://www.youtube.com/watch?v=kruCZcxn-5E&t=364s)

- **Addresses:** No answer provided.

- **Answer:** No answer found; the presenter leaves this as a question for the student to investigate.



**Answer status:** No answer found



4. Understanding limits in kernel validity
**Question**




- **Speaker:** Presenter

- **Start:** [00:07:53](https://www.youtube.com/watch?v=kruCZcxn-5E&t=473s)

- **End:** [00:07:56](https://www.youtube.com/watch?v=kruCZcxn-5E&t=476s)

- **Question:** I'm just going to explicit what this [taking limits] means?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:07:56](https://www.youtube.com/watch?v=kruCZcxn-5E&t=476s)

- **End:** [00:09:12](https://www.youtube.com/watch?v=kruCZcxn-5E&t=552s)

- **Addresses:** What it means to take the limit of a sequence of valid kernels.

- **Answer:** If you have a sequence of valid kernels and there exists a limiting kernel 𝑘 (a pointwise limit for all 𝑥 and 𝑥′), the result is that 𝑘 is also a valid kernel.



**Answer status:** Fully answered