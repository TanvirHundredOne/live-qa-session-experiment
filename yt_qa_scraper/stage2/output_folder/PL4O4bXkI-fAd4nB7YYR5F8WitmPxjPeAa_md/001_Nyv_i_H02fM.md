Questions and Answers During the Video
1. Why do we need a cost function?
**Question**




- **Speaker:** Presenter

- **Start:** [00:02:08](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=128s)

- **End:** [00:02:14](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=134s)

- **Question:** Why do we need a cost function; what is a good model versus a bad model for a given data set?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:05:19](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=319s)

- **End:** [00:06:13](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=373s)

- **Addresses:** Fully answered

- **Answer:** We need cost functions to distinguish between simple and complex models, as there are many models to choose from and many are bad. The cost function quantifies the error between the model's prediction and the actual ground truth, allowing us to determine which parameters (weights) are better for fitting the data.



**Answer status:** Fully answered



2. Does this make sense?
**Question**




- **Speaker:** Presenter

- **Start:** [00:08:29](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=509s)

- **End:** [00:08:31](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=511s)

- **Question:** Does the concept of a cost function measuring error and punishing it make sense?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:08:31](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=511s)

- **End:** [00:09:05](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=545s)

- **Addresses:** Fully answered

- **Answer:** Whenever you predict a number, it can be too high or too low, and the cost function allows you to punish these errors differently based on magnitude. Later, machine learning training algorithms will use this to find the weights that minimize the cost, fitting the data as well as possible.



**Answer status:** Fully answered



3. How to define cost functions?
**Question**




- **Speaker:** Presenter

- **Start:** [00:09:25](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=565s)

- **End:** [00:09:34](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=574s)

- **Question:** Can you define anything to be a cost function?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:09:34](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=574s)

- **End:** [00:11:21](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=681s)

- **Addresses:** Fully answered

- **Answer:** You have full freedom to define any cost function, which is often challenging in real-world applications (like medical diagnosis) where different mistakes—such as false positives versus false negatives—have different consequences.



**Answer status:** Fully answered



4. Stability to outliers
**Question**




- **Speaker:** Presenter

- **Start:** [00:11:45](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=705s)

- **End:** [00:12:02](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=722s)

- **Question:** How should a cost function handle mistakes, particularly in the presence of outliers?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:12:02](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=722s)

- **End:** [00:12:28](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=748s)

- **Addresses:** Fully answered

- **Answer:** The cost function should be robust; if there is one extreme mistake (outlier), you don't want it to dominate the entire cost function. Every point should contribute and be reflected in the total cost.



**Answer status:** Fully answered



5. Can we use MSE to compare models?
**Question**




- **Speaker:** Presenter

- **Start:** [00:15:56](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=956s)

- **End:** [00:16:08](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=968s)

- **Question:** Can we really use mean squared error to compare different models and measure their quality?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:16:11](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=971s)

- **End:** [00:22:03](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=1323s)

- **Addresses:** Fully answered

- **Answer:** Yes, by using a simple one-parameter model and calculating the sum of squared errors for various weights, we can identify which weight choice minimizes the total cost function for a specific set of data points.



**Answer status:** Fully answered



6. Any questions on this?
**Question**




- **Speaker:** Presenter

- **Start:** [00:25:03](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=1503s)

- **End:** [00:25:05](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=1505s)

- **Question:** Are there any questions on the outlier and cost function sensitivity example?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:25:09](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=1509s)

- **End:** [00:25:10](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=1510s)

- **Addresses:** Reaction only

- **Answer:** The presenter proceeds directly to defining outliers.



**Answer status:** Reaction only



7. What if my cost function looks like this?
**Question**




- **Speaker:** Audience member (implied)

- **Start:** [01:04:43](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3883s)

- **End:** [01:04:52](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3892s)

- **Question:** What if the cost function has a deep valley that is missed due to the coarse resolution of the grid search?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:04:54](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3894s)

- **End:** [01:05:46](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3946s)

- **Addresses:** Fully answered

- **Answer:** This is a true problem if you take too few grid points, which can be mitigated by using a finer-grained grid, though that increases computational cost. You can also control this if the function is Lipschitz continuous.



**Answer status:** Fully answered



8. What if I have more than two parameters?
**Question**




- **Speaker:** Presenter

- **Start:** [01:05:47](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3947s)

- **End:** [01:05:54](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3954s)

- **Question:** What happens if I have more than two parameters I'm searching for?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [01:05:57](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3957s)

- **End:** [01:06:05](https://www.youtube.com/watch?v=Nyv_i_H02fM&t=3965s)

- **Addresses:** Fully answered

- **Answer:** The complexity increases exponentially with the number of parameters.



**Answer status:** Fully answered