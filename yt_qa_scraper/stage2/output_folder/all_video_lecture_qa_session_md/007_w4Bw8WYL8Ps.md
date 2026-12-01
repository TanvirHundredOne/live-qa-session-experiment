Questions and Answers During the Video
1. Why do RL models have fewer parameters?
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:07:54](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=474s)

- **End:** [00:08:08](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=488s)

- **Question:** What is the cause for why reinforcement learning typically has several orders of magnitude fewer parameters?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:08:12](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=492s)

- **End:** [00:08:35](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=515s)

- **Addresses:** 1

- **Answer:** Current deep reinforcement learning algorithms typically have different networks playing specific roles, such as separate networks for the actor and the critic, which limits the scale compared to other models.



**Answer status:** Fully answered



2. Clarification on syntax for embedding addition
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:16:56](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1016s)

- **End:** [00:17:06](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1026s)

- **Question:** Does the plus sign in the syntax mean adding the values element-wise rather than concatenating them?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:17:06](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1026s)

- **End:** [00:17:08](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1028s)

- **Addresses:** 2

- **Answer:** That is correct.



**Answer status:** Fully answered



3. Why add instead of concatenate embeddings?
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:17:15](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1035s)

- **End:** [00:17:48](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1068s)

- **Question:** Why use addition instead of concatenation? Why did you choose that design choice?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:17:49](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1069s)

- **End:** [00:18:10](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1090s)

- **Addresses:** 3

- **Answer:** It is a design choice. Adding mixes the state embeddings and shifts them, which functions differently than concatenation.



**Answer status:** Fully answered



4. Policy used for collecting offline data
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:21:35](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1295s)

- **End:** [00:21:45](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1305s)

- **Question:** What policy was used to collect the offline data?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:21:46](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1306s)

- **End:** [00:22:32](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1352s)

- **Addresses:** 4

- **Answer:** The data comes from existing benchmarks where an agent is trained using online reinforcement learning, and its replay buffer at a certain time step is used. The framework is agnostic to the specific data collection policy.



**Answer status:** Fully answered



5. Potential for curriculum in returns-to-go
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:28:24](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1704s)

- **End:** [00:28:40](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1720s)

- **Question:** Can you think of specifying a curriculum from low to high for the expert return used in rollouts?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:28:24](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1704s)

- **End:** [00:28:42](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1722s)

- **Addresses:** 5

- **Answer:** Yes, you can increment the target return once you see the transformer exceeding that performance level.



**Answer status:** Fully answered



6. Meaning of optimality variables and returns-to-go
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:30:39](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1839s)

- **End:** [00:30:47](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1847s)

- **Question:** What do you mean by optimality variables and how do they relate to return-to-go?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:30:51](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1851s)

- **End:** [00:31:34](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=1894s)

- **Addresses:** 6

- **Answer:** Optimality variables can be thought of as binary (1 for success, 0 for failure). Conditioning the transformer on a return-to-go value acts like specifying the desired optimality, asking the model to generate the sequence of actions to satisfy that target.



**Answer status:** Fully answered



7. Evaluation metrics for performance
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:34:40](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2080s)

- **End:** [00:34:56](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2096s)

- **Question:** How exactly do you evaluate the Decision Transformer? Do you use an optimal policy to get optimal rewards?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:34:57](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2097s)

- **End:** [00:35:46](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2146s)

- **Addresses:** 7

- **Answer:** We take the maximum return from the training data and set the target return-to-go slightly higher. Performance is measured by the actual rewards obtained in the environment during rollouts.



**Answer status:** Fully answered



8. What happens with extremely high target returns?
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:39:17](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2357s)

- **End:** [00:39:44](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2384s)

- **Question:** What happens if you provide ridiculous inputs, like a target return of 10,000 when the range is 50-100?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:39:45](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2385s)

- **End:** [00:40:33](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2433s)

- **Addresses:** 8

- **Answer:** Performance tends to saturate or level off beyond a certain threshold corresponding to the best training trajectories. The model does not degrade in performance.



**Answer status:** Fully answered



9. How long does training take?
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:44:35](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2675s)

- **End:** [00:44:40](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2680s)

- **Question:** How much time does it take to train the Decision Transformer?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:44:40](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2680s)

- **End:** [00:44:57](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2697s)

- **Addresses:** 9

- **Answer:** It takes about three to five hours, depending on the quality of the GPU.



**Answer status:** Fully answered



10. Comparison of CQL and Percent BC performance
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:48:24](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2904s)

- **End:** [00:49:00](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2940s)

- **Question:** What was the CQL performance relative to the Percent BC baseline?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:49:01](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2941s)

- **End:** [00:49:57](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=2997s)

- **Addresses:** 10

- **Answer:** CQL is competitive with the Decision Transformer and generally outperforms Percent BC, as it is a more sophisticated TD-learning baseline.



**Answer status:** Fully answered



11. Intuition for sparse reward success
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [00:55:14](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3314s)

- **End:** [00:55:17](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3317s)

- **Question:** Would you expect this performance to be different if you were doing online RL?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [00:55:25](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3325s)

- **End:** [00:58:12](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3492s)

- **Addresses:** 11

- **Answer:** The intuition is that because this is offline training, the next input in the sequence is always the "correct" action. Transitioning to online RL requires addressing the exploration-exploitation challenge, which is currently an area of research.



**Answer status:** Partially answered



12. Clarification on reward probability/critic role
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [01:04:11](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3851s)

- **End:** [01:04:30](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3870s)

- **Question:** You ask the transformer to predict rewards, why do you call it a critic?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:04:30](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3870s)

- **End:** [01:04:50](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3890s)

- **Addresses:** 12

- **Answer:** The analogy is clear when considering returns-to-go, which capture the essence of future rewards like a standard critic.



**Answer status:** Fully answered



13. Predicting both actions and rewards concurrently
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [01:06:33](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=3993s)

- **End:** [01:06:44](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4004s)

- **Question:** Did you do experiments where you predict both the actions and the rewards-to-go? Can it improve performance?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:06:44](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4004s)

- **End:** [01:07:25](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4045s)

- **Addresses:** 13

- **Answer:** Preliminary experiments showed no significant improvement; in favor of simplicity, we did not try to predict them together.



**Answer status:** Fully answered



14. Will transformers take over reinforcement learning?
**Question**




- **Speaker:** Course Instructor

- **Start:** [01:12:17](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4337s)

- **End:** [01:12:31](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4351s)

- **Question:** Do you think transformers will take over RL as they have language and vision?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:12:32](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4352s)

- **End:** [01:13:10](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4390s)

- **Addresses:** 14

- **Answer:** Yes, but an important piece of the puzzle is exploration, which is non-trivial and may require modifying the current approach.



**Answer status:** Fully answered



15. Naive approach to online RL exploration
**Question**




- **Speaker:** Course Instructor

- **Start:** [01:14:45](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4485s)

- **End:** [01:15:02](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4502s)

- **Question:** What happens if I use epsilon-greedy or sample from a Boltzmann distribution? That is what RL does, so what happens with Decision Transformer?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:15:03](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4503s)

- **End:** [01:15:45](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4545s)

- **Addresses:** 15

- **Answer:** The devil is in the details regarding how exploration is controlled alongside exploitation. Preliminary evidence suggests the exact setup is not directly transferable; adjustments are necessary.



**Answer status:** Fully answered



16. Solving the credit assignment problem
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [01:16:32](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4592s)

- **End:** [01:16:57](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4617s)

- **Question:** Do you think Decision Transformer is a way to solve the credit assignment problem in RL instead of using a discount factor?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:16:58](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4618s)

- **End:** [01:17:51](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4671s)

- **Addresses:** 16

- **Answer:** A discount factor is still an important consideration and is not incompatible with Decision Transformers. It can be used in calculating returns-to-go for long-term behavior.



**Answer status:** Fully answered



17. Learning the gamma factor
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [01:17:52](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4672s)

- **End:** [01:18:07](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4687s)

- **Question:** Can you learn the gamma factor, or have a different gamma for each time step?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:18:08](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4688s)

- **End:** [01:18:22](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4702s)

- **Addresses:** 17

- **Answer:** That would be interesting, though I had not thought of it. Learning the factor could be another extension.



**Answer status:** Fully answered



18. Compatibility with Q-learning/pessimism
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [01:18:23](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4703s)

- **End:** [01:18:34](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4714s)

- **Question:** Is the transformer compatible with Q-learning, such as implementing pessimism-based loss functions?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:18:35](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4715s)

- **End:** [01:19:54](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4794s)

- **Addresses:** 18

- **Answer:** You could imagine ways to encode pessimism, but our focus was on simplicity to establish the conceptual shift to sequence modeling rather than just an architectural change.



**Answer status:** Fully answered



19. Using TD-learning instead of supervised learning
**Question**




- **Speaker:** Unknown Audience Member

- **Start:** [01:19:58](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4798s)

- **End:** [01:20:04](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4804s)

- **Question:** Do you think we can use TD-learning objectives instead of supervised learning?



**Answer**


**Response segment 1**




- **Speaker:** Aditya Grover

- **Start:** [01:20:05](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4805s)

- **End:** [01:20:32](https://www.youtube.com/watch?v=w4Bw8WYL8Ps&t=4832s)

- **Addresses:** 19

- **Answer:** It's possible; for online RL it might be necessary, but for offline RL, we were happy to see it was not necessary.



**Answer status:** Fully answered