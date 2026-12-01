Questions and Answers During the Video
1. Defining Machine Learning Assumptions
**Question**




- **Speaker:** Luciana Ferrer

- **Start:** [00:03:00](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=180s)

- **End:** [00:03:19](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=199s)

- **Question:** How do we combine knowledge with data to grow programs?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [00:03:22](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=202s)

- **End:** [00:05:58](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=358s)

- **Addresses:** The role of assumptions in machine learning pipelines.

- **Answer:** It involves integrating assumptions into feature extraction, model architecture, and the training metric, as the model ultimately represents these implicit assumptions or "knowledge" to produce a program.



**Answer status:** Fully answered



2. Optimal Decisions in Binary Classification
**Question**




- **Speaker:** Luciana Ferrer

- **Start:** [00:25:13](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1513s)

- **End:** [00:25:21](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1521s)

- **Question:** How do we make optimal decisions if we have a well-calibrated system?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [00:25:23](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1523s)

- **End:** [00:26:07](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1567s)

- **Addresses:** Maximize probability of correctness.

- **Answer:** One definition is to maximize the probability of correctness, which is achieved by choosing the class that provides the maximum posterior probability.



**Answer status:** Fully answered



3. Handling Unbalanced Priors
**Question**




- **Speaker:** Luciana Ferrer

- **Start:** [00:26:24](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1584s)

- **End:** [00:26:30](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1590s)

- **Question:** What if the priors in testing are different than in training?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [00:27:14](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1634s)

- **End:** [00:28:04](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1684s)

- **Addresses:** Effects of mismatched priors on posterior decisions.

- **Answer:** Decisions become suboptimal because the posteriors output by the system are directly affected by the priors seen in training; therefore, if deployment priors differ, standard maximum posterior decisions will fail.



**Answer status:** Fully answered



4. Addressing Uneven Costs
**Question**




- **Speaker:** Luciana Ferrer

- **Start:** [00:28:06](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1686s)

- **End:** [00:28:14](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1694s)

- **Question:** What if the costs of making one type of error are very different from the other?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [00:28:52](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1732s)

- **End:** [00:30:16](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=1816s)

- **Addresses:** Minimizing cost functions.

- **Answer:** When costs are uneven, maximum posterior decisions are suboptimal. Instead, one should minimize a weighted sum of all error types, which requires using the likelihood of the sample given the class.



**Answer status:** Fully answered



5. Calibrating ResNet
**Question**




- **Speaker:** Juan (Audience Member)

- **Start:** [00:58:11](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3491s)

- **End:** [00:58:31](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3511s)

- **Question:** You showed an example of a ResNet being poorly calibrated; is that a common behavior in other over-parameterized neural network architectures?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [00:58:32](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3512s)

- **End:** [00:59:15](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3555s)

- **Addresses:** Generality of miscalibration in neural networks.

- **Answer:** Yes, it is seen in various architectures, not just ResNet. It is a common issue caused by components like batch norm and dropout, which is an inherent side effect of complex models.



**Answer status:** Fully answered



6. Calibration in Regression
**Question**




- **Speaker:** Unknown speaker (Audience Member)

- **Start:** [00:59:29](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3569s)

- **End:** [00:59:42](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3582s)

- **Question:** Are you aware of any calibration issues in regression problems, as the talk was focused on classification?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [00:59:44](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3584s)

- **End:** [00:59:59](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3599s)

- **Addresses:** Calibration for regression.

- **Answer:** It is not my specific topic, but there is work on calibration for regression problems.



**Answer status:** Fully answered



7. Learning More About Calibration
**Question**




- **Speaker:** Online moderator

- **Start:** [01:00:18](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3618s)

- **End:** [01:00:28](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3628s)

- **Question:** Can you recommend some other resources for learning more about calibration?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [01:00:30](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3630s)

- **End:** [01:01:40](https://www.youtube.com/watch?v=mLmFhC2WsC8&t=3700s)

- **Addresses:** Recommended references for calibration research.

- **Answer:** She recommends looking into the work of Niko Brummer (an authority in speaker recognition calibration), Daniel Ramos, and Sandro Rosni, noting that their papers are mathematical but essential reading.



**Answer status:** Fully answered