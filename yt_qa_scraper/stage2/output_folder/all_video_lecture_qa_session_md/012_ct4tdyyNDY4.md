Questions and Answers During the Video
1. Addressing the Need for Foundation Models
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:04:52](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=292s)

- **End:** [00:05:13](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=313s)

- **Question:** Before getting to the feasibility or existence of robotics foundation models, is this even needed?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:05:15](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=315s)

- **End:** [00:07:32](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=452s)

- **Addresses:** Whether robotics foundation models are needed.

- **Answer:** Yes, they are likely indispensable because prior research has been limited to controlled environments (bins, tables), whereas human environments are orders of magnitude more complex and chaotic. Relying on emerging capabilities through scaling laws is necessary to bridge the gap between canned demos and real-world utility.



**Answer status:** Fully answered



2. Decoupling Data Collection from Policy Learning
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:13:06](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=786s)

- **End:** [00:13:13](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=793s)

- **Question:** For this 24/7 arm farm project, how did you do resets?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:13:14](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=794s)

- **End:** [00:13:28](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=808s)

- **Addresses:** How the team handled resets in the arm farm project.

- **Answer:** They designed the bins with banked edges so that if an object was missed, it would fall back into the bin, allowing the robot to try again without manual intervention.



**Answer status:** Fully answered



3. Task Conditioning in BC-0
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:17:15](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1035s)

- **End:** [00:17:21](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1041s)

- **Question:** How was task conditioning handled in BC-0?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:17:22](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1042s)

- **End:** [00:17:53](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1073s)

- **Addresses:** Task conditioning in the BC-0 project.

- **Answer:** Language was used in a templated representation (over 80 tasks) where they passed in a one-hot ID into the policy network to imitate the specific skill.



**Answer status:** Fully answered



4. Identifying Methods for Scaling
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:19:12](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1152s)

- **End:** [00:19:22](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1162s)

- **Question:** In the context of bitter lesson 1.0 and 2.0, how do you decide which methods meet the criteria to scale with more data and compute?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:19:24](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1164s)

- **End:** [00:20:21](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1221s)

- **Addresses:** Deciding which methods scale.

- **Answer:** It is not always obvious, but methods with fewer hard-coded heuristics or baked-in assumptions tend to be more robust and scalable than those reliant on specific, rigid implementations.



**Answer status:** Fully answered



5. Status of Robotics Foundations
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:21:28](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1288s)

- **End:** [00:22:00](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1320s)

- **Question:** If we have high-capacity architectures and internet-scale language models, why hasn't robotics been solved yet?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:22:01](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1321s)

- **End:** [00:22:40](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1360s)

- **Addresses:** Why robotics is not yet a solved field.

- **Answer:** Many in the field do not agree with the presented philosophy, and the maturity of core components (data scale, architecture adoption) varies significantly across the robotics community.



**Answer status:** Fully answered



6. Balancing Latency and Model Scale
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:29:10](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1750s)

- **End:** [00:30:59](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1859s)

- **Question:** How do you balance the need for a powerful model with many parameters against the engineering requirements for speed and low-latency interaction in a real-world environment?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:31:01](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1861s)

- **End:** [00:31:13](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1873s)

- **Addresses:** Balancing model size and latency.

- **Answer:** The team performed ablations on model size to find the balance, though specific details on the optimal trade-off point were not fully explored in the remaining slides.



**Answer status:** Partially answered



7. Gato Model Evaluation
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:32:17](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1937s)

- **End:** [00:32:32](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1952s)

- **Question:** Was the Gato model trained on your data, or was it already included in Gato?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:32:33](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1953s)

- **End:** [00:32:41](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=1961s)

- **Addresses:** Training data for the Gato baseline.

- **Answer:** The robotics team's data was not in the original Gato, so they retrained the Gato model specifically on their own data for the comparison.



**Answer status:** Fully answered



8. Data Collection Logistics
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:33:20](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2000s)

- **End:** [00:33:55](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2035s)

- **Question:** How did you collect the data and ensure quality for the 700 tasks?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:33:56](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2036s)

- **End:** [00:34:03](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2043s)

- **Addresses:** Data collection and quality control.

- **Answer:** They used teleoperators following structured, templated instructions, and later verified successes to discard unsafe or incomplete demonstrations, totaling 130,000 demonstrations.



**Answer status:** Fully answered



9. Handling Multimodal Trajectories
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:34:10](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2050s)

- **End:** [00:34:58](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2098s)

- **Question:** Did you find that your trajectories were very multimodal, and if so, how did you manage it?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:34:59](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2099s)

- **End:** [00:35:12](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2112s)

- **Addresses:** Multimodal trajectory issues.

- **Answer:** Because they used teleoperation demonstrations, the data was more homogeneous than other methods, and the architecture itself helped mitigate the issues common in "play" data.



**Answer status:** Fully answered



10. Episode Termination
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:35:13](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2113s)

- **End:** [00:35:36](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2136s)

- **Question:** How do you determine when an episode is complete?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:35:37](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2137s)

- **End:** [00:36:06](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2166s)

- **Addresses:** Determining episode completion.

- **Answer:** The policy predicts a termination action, which was marked by the human operator at the end of the teleoperation session.



**Answer status:** Fully answered



11. Cross-Robot Generalization
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:38:26](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2306s)

- **End:** [00:38:49](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2329s)

- **Question:** How did you make the data interoperable across different robots?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:38:50](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2330s)

- **End:** [00:39:10](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2350s)

- **Addresses:** Tokenization and interoperability.

- **Answer:** They tokenized the data to ensure the scheme was interoperable, though the robot does not execute actions from one robot on another; it just allows the policy to learn from disparate data distributions.



**Answer status:** Fully answered



12. Scaling Limits
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:41:07](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2467s)

- **End:** [00:41:33](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2493s)

- **Question:** Is there a limit to the scaling, or is there something magical about your current results?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:41:34](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2494s)

- **End:** [00:42:08](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2528s)

- **Addresses:** Scaling potential.

- **Answer:** They observed that as they collected more data, policies would saturate at 100%, leading them to switch to new tasks rather than continuing indefinitely. At that point, they found they could even reduce tasks without significant performance drops.



**Answer status:** Fully answered



13. Importance of Autoregressive Actions
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:42:43](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2563s)

- **End:** [00:43:10](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2590s)

- **Question:** Can you explain why removing autoregressive actions was better?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:43:11](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2591s)

- **End:** [00:43:55](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=2635s)

- **Addresses:** Benefits of removing autoregressive actions.

- **Answer:** The model might have been overfitting to specific action histories (doing in-context system identification for specific operators) rather than learning generalized motor skills.



**Answer status:** Fully answered



14. Label Noise in Data Augmentation
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:58:47](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3527s)

- **End:** [00:59:10](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3550s)

- **Question:** How do you map linguistic concepts from the wild to embodied-specific episodes without losing meaning or precision?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [00:59:11](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3551s)

- **End:** [1:00:31](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3631s)

- **Addresses:** Mapping linguistic concepts to embodied data.

- **Answer:** It is a difficult problem, and they acknowledge introducing biases. The goal is to improve upon the limited one-hot ID instruction set by making the labels closer to natural language, even if the definitions are not perfect. Some label noise is acceptable for learning.



**Answer status:** Fully answered



15. Combinatorial Generalization
**Question**




- **Speaker:** Unknown audience member

- **Start:** [1:03:33](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3813s)

- **End:** [1:04:12](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3852s)

- **Question:** Did you perform any thorough quantitative ablations on combinatorial generalization?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [1:04:13](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3853s)

- **End:** [1:04:36](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=3876s)

- **Addresses:** Quantitative evaluation of generalization.

- **Answer:** They did some combinatorial evaluations but noted the compositional space is much larger than in prior works, leaving room for more thorough analysis in the future.



**Answer status:** Partially answered



16. Semantic Reasoning Limitations
**Question**




- **Speaker:** Unknown audience member

- **Start:** [1:08:31](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4111s)

- **End:** [1:08:46](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4126s)

- **Question:** How do you handle tasks that require more semantic reasoning, like operating at specific speeds or performing numerical reasoning?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [1:08:47](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4127s)

- **End:** [1:09:30](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4170s)

- **Addresses:** Semantic reasoning for robots.

- **Answer:** Common sense reasoning is handled well by the language model planner, but low-level skill policy learning is still high-variance. They don't currently condition on speed, but it is a potential future direction.



**Answer status:** Fully answered



17. Combinatorial Generalization Thresholds
**Question**




- **Speaker:** Unknown audience member

- **Start:** [1:09:54](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4194s)

- **End:** [1:10:06](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4206s)

- **Question:** At what scale do you see combinatorial generalizations start to occur?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [1:10:07](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4207s)

- **End:** [1:10:20](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4220s)

- **Addresses:** Scale for generalization.

- **Answer:** It depends on how you define the tasks, the scale of the dataset, and the specific concepts being addressed.



**Answer status:** Partially answered



18. Text Data for Motor Skills
**Question**




- **Speaker:** Unknown audience member

- **Start:** [1:13:48](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4428s)

- **End:** [1:13:56](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4436s)

- **Question:** Is text-only data sufficient for helping motor control learning?



**Answer**


**Response segment 1**




- **Speaker:** Ted Xiao

- **Start:** [1:13:57](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4437s)

- **End:** [1:14:38](https://www.youtube.com/watch?v=ct4tdyyNDY4&t=4478s)

- **Addresses:** Sufficiency of text data for control.

- **Answer:** The hope is that reasoning concepts transfer between language and action data. He cites a paper where pre-training a policy on text-only Wikipedia data helped initialize control for Atari games.



**Answer status:** Fully answered