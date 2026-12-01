Questions and Answers During the Video
1. What is the algorithm to solve the fitting problem?
**Question**




- **Speaker:** Presenter

- **Start:** [00:00:39](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=39s)

- **End:** [00:00:51](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=51s)

- **Question:** What is the algorithm to solve this fitting problem of finding the best generative model which explains the data—which maximizes the likelihood of your data if you assume that you have a Gaussian mixture model?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:00:34](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=34s)

- **End:** [00:01:05](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=65s)

- **Addresses:** Question 1

- **Answer:** The presenter introduces the Expectation-Maximization (EM) algorithm as the tool to solve the problem of maximizing the likelihood of a generative model (like Gaussian mixture models).



**Answer status:** Fully answered



2. Why does the surrogate have a time index t?
**Question**




- **Speaker:** Audience member

- **Start:** [00:12:35](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=755s)

- **End:** [00:13:05](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=785s)

- **Question:** Why does the surrogate have a time index t, and what is the second component of the surrogate function?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:13:08](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=788s)

- **End:** [00:14:14](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=854s)

- **Addresses:** Question 2

- **Answer:** The presenter explains that the surrogate must be defined at the current parameter theta at time t, which is fixed. The blue parameters are the free ones we optimize, while the q values are derived from the model at time t.



**Answer status:** Fully answered



3. What is qkn?
**Question**




- **Speaker:** Presenter

- **Start:** [00:14:20](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=860s)

- **End:** [00:14:21](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=861s)

- **Question:** What is qkn?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:15:14](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=914s)

- **End:** [00:15:46](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=946s)

- **Addresses:** Question 3

- **Answer:** The qkn values are a type of average of the probability of the current data point when assigned to cluster k. They depend on both the data point index n and the cluster k.



**Answer status:** Fully answered



4. Why are the surrogate and original function equal at the current point?
**Question**




- **Speaker:** Presenter

- **Start:** [00:17:31](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1051s)

- **End:** [00:17:43](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1063s)

- **Question:** Why is there equality between the surrogate and the original function when we ask about the current parameters?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:18:38](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1118s)

- **End:** [00:25:53](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1553s)

- **Addresses:** Question 4

- **Answer:** By plugging in the definition of the qkn terms (the normalized weights of the Gaussian components) into the surrogate function, the terms cancel out such that the surrogate evaluated at theta-t equals the original log-likelihood function.



**Answer status:** Fully answered



5. Why is the q-term constant and removable?
**Question**




- **Speaker:** Presenter

- **Start:** [00:32:10](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1930s)

- **End:** [00:32:25](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1945s)

- **Question:** Where is the q in the denominator—why has it disappeared?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:32:28](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=1948s)

- **End:** [00:33:40](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=2020s)

- **Addresses:** Question 5

- **Answer:** The term involving the denominator q is a constant with respect to the parameters we are trying to optimize (the blue parameters), so it can be removed during the maximization step.



**Answer status:** Fully answered



6. Why don't you remove this qk here?
**Question**




- **Speaker:** Audience member

- **Start:** [00:34:08](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=2048s)

- **End:** [00:34:12](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=2052s)

- **Question:** Why don't you remove this qk here?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:34:12](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=2052s)

- **End:** [00:34:40](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=2080s)

- **Addresses:** Question 6

- **Answer:** While the qk term itself doesn't depend on the optimization parameters, it is multiplied by other terms that do depend on those parameters, so it cannot be removed.



**Answer status:** Fully answered



7. What happens when two cluster centers are equally close?
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:18](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4038s)

- **End:** [01:07:24](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4044s)

- **Question:** What happens if you have two cluster centers mu which are equally close to your x?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:07:26](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4046s)

- **End:** [01:08:13](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4093s)

- **Addresses:** Question 7

- **Answer:** The presenter notes they haven't specifically thought about this, but suggests a tie-breaking rule would be needed. In standard K-means, one must decide on an assignment, so a similar logic would apply here.



**Answer status:** Partially answered



8. What if the sigma is not close to zero?
**Question**




- **Speaker:** Audience member

- **Start:** [01:08:20](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4100s)

- **End:** [01:08:26](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4106s)

- **Question:** What if the sigma is not close to zero?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:08:26](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4106s)

- **End:** [01:08:42](https://www.youtube.com/watch?v=UA_-e9jXxv4&t=4122s)

- **Addresses:** Question 8

- **Answer:** If sigma is not close to zero, we are essentially in the general EM case rather than the specific K-means simplification.



**Answer status:** Fully answered