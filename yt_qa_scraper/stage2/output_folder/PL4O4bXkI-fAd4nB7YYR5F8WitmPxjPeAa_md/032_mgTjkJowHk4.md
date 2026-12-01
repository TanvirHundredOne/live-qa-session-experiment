Questions and Answers During the Video
1. Calculating Gradient and Hessian
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:09](https://www.youtube.com/watch?v=mgTjkJowHk4&t=9s)

- **End:** [00:00:12](https://www.youtube.com/watch?v=mgTjkJowHk4&t=12s)

- **Question:** Determine the gradient and Hessian of f with respect to X.



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:12](https://www.youtube.com/watch?v=mgTjkJowHk4&t=12s)

- **End:** [00:00:19](https://www.youtube.com/watch?v=mgTjkJowHk4&t=19s)

- **Addresses:** Calculating gradient and Hessian

- **Answer:** The speaker suggests writing down f as a function of each element in X to find the solution.



**Answer status:** Fully answered



2. Determining Joint Probability Distribution
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:22](https://www.youtube.com/watch?v=mgTjkJowHk4&t=22s)

- **End:** [00:00:26](https://www.youtube.com/watch?v=mgTjkJowHk4&t=26s)

- **Question:** Write down the joint probability distribution of the data.



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:26](https://www.youtube.com/watch?v=mgTjkJowHk4&t=26s)

- **End:** [00:00:39](https://www.youtube.com/watch?v=mgTjkJowHk4&t=39s)

- **Addresses:** Joint probability distribution

- **Answer:** Since the data is independent and identically distributed, the joint distribution can be written as a product of each probability distribution to get a simpler form.



**Answer status:** Fully answered



3. Maximizing Data Likelihood
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:39](https://www.youtube.com/watch?v=mgTjkJowHk4&t=39s)

- **End:** [00:00:45](https://www.youtube.com/watch?v=mgTjkJowHk4&t=45s)

- **Question:** Find hyper-parameters mu and sigma that maximize the likelihood of your data.



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:45](https://www.youtube.com/watch?v=mgTjkJowHk4&t=45s)

- **End:** [00:00:56](https://www.youtube.com/watch?v=mgTjkJowHk4&t=56s)

- **Addresses:** Maximizing likelihood

- **Answer:** Because the logarithm function is monotonically increasing, you may maximize the log-likelihood of your data to find the parameters.



**Answer status:** Fully answered



4. Empirical vs. True Parameter Estimation
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:00:58](https://www.youtube.com/watch?v=mgTjkJowHk4&t=58s)

- **End:** [00:01:04](https://www.youtube.com/watch?v=mgTjkJowHk4&t=64s)

- **Question:** Compare your empirical estimate to the true parameter values to see whether your estimate is biased or unbiased.



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:01:04](https://www.youtube.com/watch?v=mgTjkJowHk4&t=64s)

- **End:** [00:01:14](https://www.youtube.com/watch?v=mgTjkJowHk4&t=74s)

- **Addresses:** Comparing estimates

- **Answer:** The speaker advises keeping in mind that the empirical estimate depends on all random variables when making this comparison.



**Answer status:** Fully answered



5. Implementing K-means Algorithm
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:01:14](https://www.youtube.com/watch?v=mgTjkJowHk4&t=74s)

- **End:** [00:01:27](https://www.youtube.com/watch?v=mgTjkJowHk4&t=87s)

- **Question:** Implement the K-means algorithm and apply it to two-dimensional data and three-dimensional RGB values of an image.



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:01:27](https://www.youtube.com/watch?v=mgTjkJowHk4&t=87s)

- **End:** [00:01:39](https://www.youtube.com/watch?v=mgTjkJowHk4&t=99s)

- **Addresses:** Implementation initialization

- **Answer:** Initialize your cluster centers either from your data by subsampling some points or by choosing random points in the scale of the data.



**Answer status:** Partially answered (provides initialization instructions, but not full implementation logic)



6. Tuning K-means Model Complexity
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:01:39](https://www.youtube.com/watch?v=mgTjkJowHk4&t=99s)

- **End:** [00:01:45](https://www.youtube.com/watch?v=mgTjkJowHk4&t=105s)

- **Question:** Which value of K provides the best cost function?



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:01:45](https://www.youtube.com/watch?v=mgTjkJowHk4&t=105s)

- **End:** [00:02:00](https://www.youtube.com/watch?v=mgTjkJowHk4&t=120s)

- **Addresses:** Tuning K

- **Answer:** Try different values of K to see which gives a better cost function, but note that the highest value for K does not necessarily represent the best fit; the speaker suggests checking out the Bayesian Information Criterion to choose model complexity.



**Answer status:** Fully answered



7. Compressing Images with K-means
**Question**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:02:04](https://www.youtube.com/watch?v=mgTjkJowHk4&t=124s)

- **End:** [00:02:20](https://www.youtube.com/watch?v=mgTjkJowHk4&t=140s)

- **Question:** How do you compress an image using the K-means algorithm?



**Answer**


**Response segment 1**




- **Speaker:** Mahdi Hajab (Presenter)

- **Start:** [00:02:10](https://www.youtube.com/watch?v=mgTjkJowHk4&t=130s)

- **End:** [00:02:27](https://www.youtube.com/watch?v=mgTjkJowHk4&t=147s)

- **Addresses:** Image compression process

- **Answer:** Transform the image into a vector of RGB values in three dimensions and then apply the K-means algorithm, keeping in mind that you can early terminate the algorithm if the cost function is not improving.



**Answer status:** Fully answered