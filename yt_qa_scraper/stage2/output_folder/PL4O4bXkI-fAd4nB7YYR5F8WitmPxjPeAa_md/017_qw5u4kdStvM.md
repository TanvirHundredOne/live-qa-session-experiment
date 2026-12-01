Questions and Answers During the Video
1. Convexity Property Proofs
**Question**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:00:56](https://www.youtube.com/watch?v=qw5u4kdStvM&t=56s)

- **End:** [00:01:24](https://www.youtube.com/watch?v=qw5u4kdStvM&t=84s)

- **Question:** Prove that the sum of convex functions is convex, the composition of a convex and increasing function is convex, the composition of a convex function and an affine function is convex, and that strictly convex functions have only unique minima.



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:01:24](https://www.youtube.com/watch?v=qw5u4kdStvM&t=84s)

- **End:** [00:01:45](https://www.youtube.com/watch?v=qw5u4kdStvM&t=105s)

- **Addresses:** The usefulness of these proofs for machine learning, specifically loss functions (linear/logistic regression).

- **Answer:** These properties are highlighted as useful foundations for machine learning, particularly because loss functions in models like linear and logistic regression often take the form of a sum of individual losses over data points.



**Answer status:** Partially answered (The presenter explains *why* the question is important but does not provide the mathematical proofs themselves in the video).



2. Multiclass classification formulation
**Question**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:02:19](https://www.youtube.com/watch?v=qw5u4kdStvM&t=139s)

- **End:** [00:02:53](https://www.youtube.com/watch?v=qw5u4kdStvM&t=173s)

- **Question:** How do we formulate multiclass classification with K categories when we have K sets of parameters WK, and how do we assign a class based on scalar products of data points with these parameters?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:02:53](https://www.youtube.com/watch?v=qw5u4kdStvM&t=173s)

- **End:** [00:03:03](https://www.youtube.com/watch?v=qw5u4kdStvM&t=183s)

- **Addresses:** The limitation of using a direct "Max" function.

- **Answer:** Using a direct "Max" function is discouraged because it is not differentiable and does not provide a valid probability distribution over the classes.



**Response segment 2**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:03:03](https://www.youtube.com/watch?v=qw5u4kdStvM&t=183s)

- **End:** [00:04:21](https://www.youtube.com/watch?v=qw5u4kdStvM&t=261s)

- **Addresses:** The solution using the softmax function.

- **Answer:** The softmax function is used to convert model outputs into a probability distribution where the sum of probabilities across all classes equals one, preserving the order of the original scalar products.



**Answer status:** Fully answered.



3. Statistical properties of multiclass log-likelihood
**Question**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:04:45](https://www.youtube.com/watch?v=qw5u4kdStvM&t=285s)

- **End:** [00:04:54](https://www.youtube.com/watch?v=qw5u4kdStvM&t=294s)

- **Question:** Derive the log-likelihood gradient with respect to WK and prove that this log-likelihood is a convex function.



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:04:54](https://www.youtube.com/watch?v=qw5u4kdStvM&t=294s)

- **End:** [00:04:58](https://www.youtube.com/watch?v=qw5u4kdStvM&t=298s)

- **Addresses:** N/A

- **Answer:** No answer found (The presenter merely states this is what the students are asked to do in the exercise set).



**Answer status:** No answer found.



4. Mixture of linear regressions model characteristics
**Question**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:06:23](https://www.youtube.com/watch?v=qw5u4kdStvM&t=383s)

- **End:** [00:07:02](https://www.youtube.com/watch?v=qw5u4kdStvM&t=422s)

- **Question:** What is the maximum likelihood estimator for parameters W and P in a mixture of linear regressions, is the likelihood function jointly convex, and is the model identifiable (e.g., as data goes to infinity)?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Anastasia)

- **Start:** [00:07:02](https://www.youtube.com/watch?v=qw5u4kdStvM&t=422s)

- **End:** [00:07:05](https://www.youtube.com/watch?v=qw5u4kdStvM&t=425s)

- **Addresses:** N/A

- **Answer:** No answer found (The presenter frames these as questions for the student to solve within the problem set).



**Answer status:** No answer found.