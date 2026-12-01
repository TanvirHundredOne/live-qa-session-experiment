Questions and Answers During the Video
1. Impact of input probability distribution on learning
**Question**




- **Speaker:** Audience member

- **Start:** [00:59:42](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3582s)

- **End:** [00:59:51](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3591s)

- **Question:** How does the input probability distribution (P(X)) impact the learning algorithm, and does it matter if P(X) is different in the training versus the test data?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [00:59:52](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3592s)

- **End:** [01:00:36](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3636s)

- **Addresses:** Impact of different distributions in training vs. test data.

- **Answer:** If the training and test distributions differ, there is a theoretical correction term that accounts for this discrepancy, provided one distribution doesn't completely vanish in a specific region of the space (where learning would be impossible).



**Response segment 2**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:00:37](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3637s)

- **End:** [01:01:31](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3691s)

- **Addresses:** General impact of P(X) on the learning algorithm.

- **Answer:** P(X) dictates the relative importance of different parts of the input space, influencing which areas the algorithm prioritizes during training. While it affects the final hypothesis choice, the algorithm is not actively learning the input distribution itself.



**Answer status:** Fully answered



2. Role of probability of input given output
**Question**




- **Speaker:** Audience member

- **Start:** [01:01:31](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3691s)

- **End:** [01:01:43](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3703s)

- **Question:** You introduced P(Y|X) and P(X), but will the probability of X given Y (P(X|Y)) ever play a role?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:01:44](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3704s)

- **End:** [01:02:07](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3727s)

- **Addresses:** Potential role of P(X|Y).

- **Answer:** While P(X|Y) could theoretically be used to infer the input from a given output, it generally does not play a standard role in the supervised learning framework described.



**Answer status:** Fully answered



3. Training input generation and distribution consistency
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:26](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3806s)

- **End:** [01:03:36](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3816s)

- **Question:** Clarification on choosing inputs according to a probability distribution (P(X)).



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:03:36](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3816s)

- **End:** [01:04:02](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3842s)

- **Addresses:** Input distribution requirements.

- **Answer:** Inputs should be chosen independently according to the distribution. Using the same distribution for training and testing is necessary to ensure learning feasibility; switching distributions between training and testing leads to poor performance.



**Answer status:** Fully answered



4. Defining poor generalization
**Question**




- **Speaker:** Audience member

- **Start:** [01:04:03](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3843s)

- **End:** [01:04:08](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3848s)

- **Question:** Can you clarify what you mean by poor generalization?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:04:08](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3848s)

- **End:** [01:04:27](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3867s)

- **Addresses:** Definition of poor generalization.

- **Answer:** Poor generalization refers to a significant discrepancy between the in-sample error (Ein) and the out-of-sample error (Eout), which will be formally quantified as the generalization error in the upcoming theoretical lectures.



**Answer status:** Fully answered



5. Principled choice of error weights
**Question**




- **Speaker:** Audience member

- **Start:** [01:04:27](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3867s)

- **End:** [01:04:49](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3889s)

- **Question:** Regarding the fingerprint verification examples (supermarket vs. CIA), is there a principled way to choose the relative weights for false accepts and false rejects?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:04:49](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3889s)

- **End:** [01:06:11](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3971s)

- **Addresses:** Principled way to assign error weights.

- **Answer:** Yes, one must estimate the actual costs—financial, security, or human—associated with each type of error (e.g., lost revenue vs. national security breach). The weights are not arbitrary but should reflect the user's domain-specific risks and priorities.



**Answer status:** Fully answered



6. Impact of distribution structure on error
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:15](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3975s)

- **End:** [01:06:33](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3993s)

- **Question:** Will the theory quantify errors resulting from not knowing parts of P(X), especially if it has long tails?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:06:33](https://www.youtube.com/watch?v=L_0efNkdGMc&t=3993s)

- **End:** [01:07:29](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4049s)

- **Addresses:** Impact of P(X) structure on learning.

- **Answer:** Because P(X) is unknown and we do not attempt to learn it, the theoretical guarantees hold regardless of its structure (including long tails), provided the train/test distribution consistency is maintained. We treat any outlier-induced errors as part of the overall in-sample or out-of-sample error.



**Answer status:** Fully answered



7. Scaling error measures
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:30](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4050s)

- **End:** [01:07:39](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4059s)

- **Question:** What happens in the case where both false positives and negatives have high error values?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:07:39](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4059s)

- **End:** [01:08:11](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4091s)

- **Addresses:** Impact of scaling error weights.

- **Answer:** Scaling both error types by the same constant makes no difference to the learning outcome, as you are simply minimizing a scaled version of the error measure. Only their relative weights impact the algorithm's emphasis.



**Answer status:** Fully answered



8. Squared error and closed-form solutions
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:44](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4184s)

- **End:** [01:09:50](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4190s)

- **Question:** Can you provide an example of the squared error measure resulting in a closed-form solution?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:09:50](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4190s)

- **End:** [01:11:01](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4261s)

- **Addresses:** Squared error and closed-form solutions.

- **Answer:** Linear regression uses a squared error measure, which is differentiable and allows for a simple closed-form solution for the weight vector: W = (XTX)^-1 XT Y.



**Answer status:** Fully answered



9. Imbalanced target output probabilities
**Question**




- **Speaker:** Audience member

- **Start:** [01:11:02](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4262s)

- **End:** [01:11:25](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4285s)

- **Question:** If the probability of Y=1 and Y=-1 is not balanced, should you do something regarding P(X) or the state of your error?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:11:27](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4287s)

- **End:** [01:12:02](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4322s)

- **Addresses:** Handling imbalanced target distributions.

- **Answer:** An imbalanced output distribution is a result of the underlying P(X) and P(Y|X). One should analyze these building quantities to determine the appropriate response, as they directly impact the learning process.



**Answer status:** Fully answered



10. Costs vs. Rewards
**Question**




- **Speaker:** Audience member

- **Start:** [01:12:04](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4324s)

- **End:** [01:12:15](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4335s)

- **Question:** Is there a case where you can use rewards instead of costs (i.e., negative values)?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:12:15](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4335s)

- **End:** [01:12:28](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4348s)

- **Addresses:** Costs vs. rewards.

- **Answer:** Yes, they are equivalent; you are simply maximizing a reward rather than minimizing a cost.



**Answer status:** Fully answered



11. Input space vs. Training data
**Question**




- **Speaker:** Audience member

- **Start:** [01:12:30](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4350s)

- **End:** [01:12:44](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4364s)

- **Question:** Does the input space include just the training data points or all possible points?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:12:44](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4364s)

- **End:** [01:13:08](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4388s)

- **Addresses:** Definition of input space.

- **Answer:** The input space covers all possible points, while the training data is only a specific subset (N points) drawn from that space.



**Answer status:** Fully answered



12. Transformation vs. Feature extraction
**Question**




- **Speaker:** Audience member

- **Start:** [01:13:13](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4393s)

- **End:** [01:13:25](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4405s)

- **Question:** What is the relation between the nonlinear transformation (phi) and something like Principal Component Analysis?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:13:26](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4406s)

- **End:** [01:15:58](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4558s)

- **Addresses:** Transformation vs. PCA.

- **Answer:** They serve different purposes. Nonlinear transformation is used to implement more sophisticated hypotheses using linear methods. Other techniques like PCA or feature extraction focus on compressing inputs or removing irrelevant data, though both are technically forms of feature processing.



**Answer status:** Fully answered



13. Target function vs. Final hypothesis
**Question**




- **Speaker:** Audience member

- **Start:** [01:16:14](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4574s)

- **End:** [01:16:40](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4600s)

- **Question:** When you subtract Y by f(x), does it mean you have P(Y|X)?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:16:40](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4600s)

- **End:** [01:17:21](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4641s)

- **Addresses:** Target function vs. distribution.

- **Answer:** The target f(x) is the expected value of Y given X. Subtracting f(x) from Y yields the noise component, which averages around zero. This is a model characterization of the target distribution versus function, distinct from any specific learning model like linear regression.



**Answer status:** Fully answered



14. Improving generalization and minimizing error
**Question**




- **Speaker:** Audience member

- **Start:** [01:17:31](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4651s)

- **End:** [01:17:45](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4665s)

- **Question:** Is there a way to simultaneously improve generalization and minimize error?



**Answer**


**Response segment 1**




- **Speaker:** Professor Yaser Abu-Mostafa

- **Start:** [01:17:45](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4665s)

- **End:** [01:18:03](https://www.youtube.com/watch?v=L_0efNkdGMc&t=4683s)

- **Addresses:** Tradeoff between complexity and performance.

- **Answer:** You will be provided with the tools to answer this question at the end of the next four lectures.



**Answer status:** Partially answered (Delayed)