Questions and Answers During the Video
1. Questions on previous lecture material
**Question**




- **Speaker:** Presenter

- **Start:** [00:03:06](https://www.youtube.com/watch?v=jDPojuoPhio&t=186s)

- **End:** [00:03:14](https://www.youtube.com/watch?v=jDPojuoPhio&t=194s)

- **Question:** Were there any questions you had on the last part from there?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:03:14](https://www.youtube.com/watch?v=jDPojuoPhio&t=194s)

- **End:** [00:03:16](https://www.youtube.com/watch?v=jDPojuoPhio&t=196s)

- **Addresses:** 1

- **Answer:** No audience response is provided, leading the presenter to move on.



**Answer status:** Fully answered (by silence/transition).



2. Computational complexity of gradient descent
**Question**




- **Speaker:** Audience member

- **Start:** [00:17:41](https://www.youtube.com/watch?v=jDPojuoPhio&t=1061s)

- **End:** [00:18:06](https://www.youtube.com/watch?v=jDPojuoPhio&t=1086s)

- **Question:** What is the computational complexity of gradient descent? How many steps do you need and how expensive is one step?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:18:07](https://www.youtube.com/watch?v=jDPojuoPhio&t=1087s)

- **End:** [00:18:55](https://www.youtube.com/watch?v=jDPojuoPhio&t=1135s)

- **Addresses:** 2

- **Answer:** The presenter explains there are two components: how expensive one step is (which depends on the model architecture and is often offloaded to software frameworks like PyTorch for automatic differentiation/backpropagation) and how many steps are needed (which is understood for convex functions but difficult to quantify for non-convex ones).



**Answer status:** Fully answered.



3. Ideal step size for gradient descent
**Question**




- **Speaker:** Presenter

- **Start:** [00:19:59](https://www.youtube.com/watch?v=jDPojuoPhio&t=1199s)

- **End:** [00:20:12](https://www.youtube.com/watch?v=jDPojuoPhio&t=1212s)

- **Question:** What step size would be good here? Can you tell me like depending on what gamma what gamma should we use if you want to make quick progress?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [00:20:16](https://www.youtube.com/watch?v=jDPojuoPhio&t=1216s)

- **End:** [00:20:19](https://www.youtube.com/watch?v=jDPojuoPhio&t=1219s)

- **Addresses:** 3

- **Answer:** Gamma = 1.



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [00:20:20](https://www.youtube.com/watch?v=jDPojuoPhio&t=1220s)

- **End:** [00:20:41](https://www.youtube.com/watch?v=jDPojuoPhio&t=1241s)

- **Addresses:** 3

- **Answer:** The presenter confirms that gamma = 1 allows reaching the true minimizer (y-bar) in one step for this specific simple case.



**Answer status:** Fully answered.



4. Behavior at gamma = 2
**Question**




- **Speaker:** Presenter

- **Start:** [00:22:21](https://www.youtube.com/watch?v=jDPojuoPhio&t=1341s)

- **End:** [00:22:33](https://www.youtube.com/watch?v=jDPojuoPhio&t=1353s)

- **Question:** What will happen if I take gamma equal 2? What is special with that step size?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:22:44](https://www.youtube.com/watch?v=jDPojuoPhio&t=1364s)

- **End:** [00:22:52](https://www.youtube.com/watch?v=jDPojuoPhio&t=1372s)

- **Addresses:** 4

- **Answer:** The presenter explains that you reach the reflection point of where you were on the opposite side of the optimum.



**Answer status:** Fully answered.



5. Learning rate threshold and divergence
**Question**




- **Speaker:** Presenter

- **Start:** [00:23:01](https://www.youtube.com/watch?v=jDPojuoPhio&t=1381s)

- **End:** [00:23:41](https://www.youtube.com/watch?v=jDPojuoPhio&t=1421s)

- **Question:** What happens when gamma is larger than two? Why does it diverge?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:23:03](https://www.youtube.com/watch?v=jDPojuoPhio&t=1383s)

- **End:** [00:23:40](https://www.youtube.com/watch?v=jDPojuoPhio&t=1420s)

- **Addresses:** 5

- **Answer:** You get further away from the optimum with every step, increasing your distance rather than decreasing it.



**Answer status:** Fully answered.



6. Real-world applicability of learning rate threshold
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:56](https://www.youtube.com/watch?v=jDPojuoPhio&t=1736s)

- **End:** [00:29:03](https://www.youtube.com/watch?v=jDPojuoPhio&t=1743s)

- **Question:** Can you give us the threshold gamma for real-world problems?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:29:14](https://www.youtube.com/watch?v=jDPojuoPhio&t=1754s)

- **End:** [00:29:40](https://www.youtube.com/watch?v=jDPojuoPhio&t=1780s)

- **Addresses:** 6

- **Answer:** In general, it is impossible to compute such a threshold in practice because it depends on the complex landscape of the loss function, which varies by direction and position.



**Answer status:** Fully answered.



7. Clarification on O vs. Theta notation
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:49](https://www.youtube.com/watch?v=jDPojuoPhio&t=3229s)

- **End:** [00:53:54](https://www.youtube.com/watch?v=jDPojuoPhio&t=3234s)

- **Question:** Why do I use O and not Theta?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:53:54](https://www.youtube.com/watch?v=jDPojuoPhio&t=3234s)

- **End:** [00:53:58](https://www.youtube.com/watch?v=jDPojuoPhio&t=3238s)

- **Addresses:** 7

- **Answer:** The presenter explains that Theta would mean at least as expensive and at most as expensive, implying a tight bound.



**Answer status:** Fully answered.



8. Proof of SGD convergence
**Question**




- **Speaker:** Audience member

- **Start:** [00:55:27](https://www.youtube.com/watch?v=jDPojuoPhio&t=3327s)

- **End:** [00:55:32](https://www.youtube.com/watch?v=jDPojuoPhio&t=3332s)

- **Question:** How do we prove that SGD works?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:55:34](https://www.youtube.com/watch?v=jDPojuoPhio&t=3334s)

- **End:** [00:56:04](https://www.youtube.com/watch?v=jDPojuoPhio&t=3364s)

- **Addresses:** 8

- **Answer:** The proof demonstrates that while individual steps may not make progress (some steps are worse), the algorithm makes positive progress in expectation over the randomness of the sampled data points.



**Answer status:** Fully answered.



9. Convergence to optimum with high probability
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:25](https://www.youtube.com/watch?v=jDPojuoPhio&t=3985s)

- **End:** [01:06:46](https://www.youtube.com/watch?v=jDPojuoPhio&t=4006s)

- **Question:** Can you prove that I converge to the optimum even with high probability?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:06:38](https://www.youtube.com/watch?v=jDPojuoPhio&t=3998s)

- **End:** [01:06:47](https://www.youtube.com/watch?v=jDPojuoPhio&t=4007s)

- **Addresses:** 9

- **Answer:** Yes, such results exist for limited classes of models (e.g., convex models), but it is generally not proven for deep learning.



**Answer status:** Fully answered.



10. Random sampling vs. shuffling
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:58](https://www.youtube.com/watch?v=jDPojuoPhio&t=4018s)

- **End:** [01:07:04](https://www.youtube.com/watch?v=jDPojuoPhio&t=4024s)

- **Question:** Do we really take a random point or are we doing a shuffling of the data set?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:07:07](https://www.youtube.com/watch?v=jDPojuoPhio&t=4027s)

- **End:** [01:08:05](https://www.youtube.com/watch?v=jDPojuoPhio&t=4085s)

- **Addresses:** 10

- **Answer:** In practice, people shuffle the data; going through the entire dataset once is called an epoch, after which they have new randomness. There is some theory suggesting that shuffling is sufficient.



**Answer status:** Fully answered.



11. Can we randomly select features?
**Question**




- **Speaker:** Audience member

- **Start:** [01:17:58](https://www.youtube.com/watch?v=jDPojuoPhio&t=4678s)

- **End:** [01:18:07](https://www.youtube.com/watch?v=jDPojuoPhio&t=4687s)

- **Question:** Can we also select randomly select features instead of selecting data points?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:18:09](https://www.youtube.com/watch?v=jDPojuoPhio&t=4689s)

- **End:** [01:19:08](https://www.youtube.com/watch?v=jDPojuoPhio&t=4748s)

- **Addresses:** 11

- **Answer:** For general models, no; the sum structure in machine learning is over data points. Features are much more subtle and interdependent in this setup. Some specific problems, like linear regression, might allow coordinate descent, but for general machine learning, we sample data points, not features.



**Answer status:** Fully answered.