Questions and Answers During the Video
1. How much cheaper is stochastic gradient descent?
**Question**




- **Speaker:** Presenter

- **Start:** [00:06:18](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=378s)

- **End:** [00:06:26](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=386s)

- **Question:** How much cheaper is it actually now that we do stochastic gradient descent in this particular setting?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:06:26](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=386s)

- **End:** [00:10:27](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=627s)

- **Addresses:** The relative cost efficiency of stochastic gradient descent versus full gradient descent.

- **Answer:** The presenter explains that stochastic gradient descent (SGD) is significantly cheaper because it only uses one data point per step, leading to a complexity of O(d) for a single vector operation, whereas the full gradient requires O(nd) due to the matrix-vector multiplication.



**Answer status:** Fully answered



2. Does the zero-one sub-gradient make gradient descent useless?
**Question**




- **Speaker:** Audience member

- **Start:** [00:33:36](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=2016s)

- **End:** [00:33:49](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=2029s)

- **Question:** Is the zero-one sub-gradient a useless sub-gradient if you use it for gradient descent?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:33:51](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=2031s)

- **End:** [00:35:21](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=2121s)

- **Addresses:** The utility of a zero sub-gradient in optimization.

- **Answer:** The presenter agrees that if the gradient is zero, the algorithm doesn't move, but notes this is actually an interesting observation because it indicates you have likely reached an optimum for a convex function, meaning there is no way to improve.



**Answer status:** Fully answered



3. How do you construct a matrix A for a constraint set C?
**Question**




- **Speaker:** Audience member (via Zoom)

- **Start:** [01:08:58](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4138s)

- **End:** [01:09:15](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4155s)

- **Question:** If you have a set C, how could I construct a matrix A which would describe my set C?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:09:16](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4156s)

- **End:** [01:10:17](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4217s)

- **Addresses:** The feasibility of using a matrix A to describe any constraint set.

- **Answer:** The presenter clarifies that this is only possible for sets called polytopes (defined by linear constraints) and is not always possible for all types of sets, such as circles, where the required matrix would have to be infinitely large.



**Answer status:** Fully answered



4. Are there algorithms that can approximate any constraint set?
**Question**




- **Speaker:** Audience member (via Zoom)

- **Start:** [01:12:53](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4373s)

- **End:** [01:13:00](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4380s)

- **Question:** Are there algorithms which can approximate any constraint set?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:13:00](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4380s)

- **End:** [01:13:48](https://www.youtube.com/watch?v=yA4WgoQ6ydc&t=4428s)

- **Addresses:** The existence of general approximation algorithms for constraint sets.

- **Answer:** The presenter expresses uncertainty regarding general approximation algorithms, noting that in machine learning, complexity is typically encoded in the cost function rather than the geometry of constraint sets.



**Answer status:** Partially answered