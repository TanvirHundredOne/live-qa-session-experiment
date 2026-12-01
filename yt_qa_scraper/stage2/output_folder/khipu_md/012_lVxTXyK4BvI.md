Questions and Answers During the Video
1. Generalization in Reinforcement Learning
**Question**




- **Speaker:** Unknown audience member

- **Start:** [01:05:11](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=3911s)

- **End:** [01:05:24](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=3924s)

- **Question:** What is your take on the generalization properties of reinforcement learning, especially when compared to fields like computer vision or NLP, which have foundation models or agents that generalize to new settings?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Pablo Castro)

- **Start:** [02:17:43](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=8263s)

- **End:** [02:18:22](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=8302s)

- **Addresses:** [01:05:11](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=3911s)-[01:05:24](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=3924s)

- **Answer:** The presenter discusses that not all states count the same way; if an agent spends more time in a state, a better approximation is needed. He suggests using a fraction of time spent in a state to weight attention and applying gradient descent on a differentiable function approximator, like a neural network, to find a local minimum without relying on environment assumptions.



**Answer status:** Partially answered (addressed technical approach to function approximation, but the conceptual comparison to foundation models in RL remains broad/incomplete).



2. Dealing with Correlated Noise in Action Execution
**Question**




- **Speaker:** Unknown audience member

- **Start:** [02:48:14](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=10094s)

- **End:** [02:49:13](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=10153s)

- **Question:** How can you take into account a situation where the subject making an action is uncalibrated or imperfect, leading to an action with a mistake that is similar to the intended state but not the same, or contains correlated noise?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Pablo Castro)

- **Start:** [02:50:06](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=10206s)

- **End:** [02:51:00](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=10260s)

- **Addresses:** [02:48:14](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=10094s)-[02:49:13](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=10153s)

- **Answer:** The presenter suggests two approaches: generalizing over the action space (e.g., predicting values for specific actions as inputs) so the network learns to account for similar actions, or leveraging knowledge about the specific structure of the noise if it is known.



**Answer status:** Fully answered.



3. Dealing with Minority Groups and Fairness
**Question**




- **Speaker:** Unknown audience member

- **Start:** [06:03:19](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=21799s)

- **End:** [06:05:59](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=21959s)

- **Question:** How do you handle cases where you have a plentiful attribute that leads to spurious correlations, such as gender bias in professions, and how can you minimize the data needed to audit fairness for minority groups?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Sarah)

- **Start:** [06:05:04](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=21904s)

- **End:** [06:06:00](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=21960s)

- **Addresses:** [06:03:19](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=21799s)-[06:05:59](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=21959s)

- **Answer:** The presenter explains that approaches differ for oversampled attributes leading to spurious correlations. She recommends using a small holdout of the target property to measure similarity, surface additional properties, and check if specific subsets have higher error rates, noting that minimizing required data is an active area of research.



**Answer status:** Fully answered.



4. Definition of Fairness in AI
**Question**




- **Speaker:** Unknown audience member

- **Start:** [06:20:26](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=22826s)

- **End:** [06:21:37](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=22897s)

- **Question:** Should we be demanding more fairness and defining what we mean by it as a collective group, given that anything can be proved fair or unfair? How do we look at rewards to ensure fairness?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Sarah)

- **Start:** [06:22:12](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=22932s)

- **End:** [06:22:30](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=22950s)

- **Addresses:** [06:20:26](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=22826s)-[06:21:37](https://www.youtube.com/watch?v=lVxTXyK4BvI&t=22897s)

- **Answer:** The presenter agrees this is a major challenge, noting that there is currently no universal definition of fairness, and that we are struggling even to adhere to legally protected attributes.



**Answer status:** Fully answered.