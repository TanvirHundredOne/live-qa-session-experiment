Questions and Answers During the Video
1. Optimal Decisions with Skewed Costs
**Question**




- **Speaker:** Audience member

- **Start:** [01:29:58](https://www.youtube.com/watch?v=8s78UMK_jdI&t=5398s)

- **End:** [01:30:35](https://www.youtube.com/watch?v=8s78UMK_jdI&t=5435s)

- **Question:** In cases with a very skewed cost matrix, wouldn't you advocate for optimizing the model during training for that cost function rather than using it a posteriori for decision boundaries, especially if the data set is well-balanced and the model might be Bayes optimal?



**Answer**


**Response segment 1**




- **Speaker:** Luciana Ferrer

- **Start:** [01:30:39](https://www.youtube.com/watch?v=8s78UMK_jdI&t=5439s)

- **End:** [01:30:55](https://www.youtube.com/watch?v=8s78UMK_jdI&t=5455s)

- **Addresses:** Addresses the challenge of optimizing skewed costs during training.

- **Answer:** The problem with the Expected Calibration Error (ECE) metric is that it is not smooth, making it very difficult to optimize using current gradient-based approaches.



**Answer status:** Fully answered



2. Incentives for Data Sharing
**Question**




- **Speaker:** Audience member

- **Start:** [02:07:25](https://www.youtube.com/watch?v=8s78UMK_jdI&t=7645s)

- **End:** [02:08:00](https://www.youtube.com/watch?v=8s78UMK_jdI&t=7680s)

- **Question:** What are the incentives to encourage people to share their data for purposes like early detection of conditions such as autism, while keeping a distance from the potential negative implications of AI?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [02:07:25](https://www.youtube.com/watch?v=8s78UMK_jdI&t=7645s)

- **End:** [02:08:07](https://www.youtube.com/watch?v=8s78UMK_jdI&t=7687s)

- **Addresses:** Addresses the question of how to incentivize data sharing.

- **Answer:** The speaker argues that when individuals receive direct benefits, such as therapeutic interventions through games, they are incentivized to share their data for larger purposes like developing screening tools.



**Answer status:** Fully answered



3. Kernel Machines vs. Neural Networks
**Question**




- **Speaker:** Audience member

- **Start:** [02:51:19](https://www.youtube.com/watch?v=8s78UMK_jdI&t=10279s)

- **End:** [02:52:00](https://www.youtube.com/watch?v=8s78UMK_jdI&t=10320s)

- **Question:** You mentioned a theorem separating kernel machines versus wide neural networks where the neural network requires fewer samples to learn; is there an analog where a target function is easily expressible by a kernel machine, allowing it to be learned more efficiently than by a neural network?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [02:52:03](https://www.youtube.com/watch?v=8s78UMK_jdI&t=10323s)

- **End:** [02:52:14](https://www.youtube.com/watch?v=8s78UMK_jdI&t=10334s)

- **Addresses:** Addresses the existence of functions easier to learn via kernel machines.

- **Answer:** The presenter confirms that if a target function is designed to have a small norm in a kernel space, it can indeed be learned more effectively by a kernel machine than by a neural network.



**Answer status:** Fully answered



4. Detecting Polarized Tweets
**Question**




- **Speaker:** Audience member

- **Start:** [04:07:38](https://www.youtube.com/watch?v=8s78UMK_jdI&t=14858s)

- **End:** [04:08:20](https://www.youtube.com/watch?v=8s78UMK_jdI&t=14900s)

- **Question:** How do you detect polarized tweets, and how would you have liked to detect them, specifically regarding your insights for others to continue working on this?



**Answer**


**Response segment 1**




- **Speaker:** Anna

- **Start:** [04:08:23](https://www.youtube.com/watch?v=8s78UMK_jdI&t=14903s)

- **End:** [04:08:48](https://www.youtube.com/watch?v=8s78UMK_jdI&t=14928s)

- **Addresses:** Addresses the detection of polarized topics.

- **Answer:** The speaker explains that they detect polarized topics (like pro vs. anti-vaccine, or abortion) rather than just individual tweets, often focusing on topics known to be polarized beforehand.



**Answer status:** Partially answered (Addressed the current methodology, but did not elaborate on alternative desired detection methods/future insights).



5. Loss Functions and Contrastive Learning
**Question**




- **Speaker:** Audience member

- **Start:** [06:48:00](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24480s)

- **End:** [06:48:25](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24505s)

- **Question:** Do you think the loss function, particularly contrastive learning, can be expressive enough to separate different classes in the context of visual information?



**Answer**


**Response segment 1**




- **Speaker:** Jorge

- **Start:** [06:48:26](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24506s)

- **End:** [06:49:27](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24567s)

- **Addresses:** Addresses the role of loss functions in visual representation.

- **Answer:** Jorge acknowledges that loss functions like contrastive learning are valid and effective for pre-training, but emphasizes that they are built on the same core visual modules (convolutions and attention) which remain the primary focus for computing visual information.



**Answer status:** Fully answered



6. Positional Embeddings in Transformers
**Question**




- **Speaker:** Audience member

- **Start:** [06:49:42](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24582s)

- **End:** [06:50:23](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24623s)

- **Question:** Why do we need positional embeddings, and why do we map them to higher dimensions instead of using raw X and Y coordinates for the position of a patch?



**Answer**


**Response segment 1**




- **Speaker:** Jorge

- **Start:** [06:50:23](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24623s)

- **End:** [06:51:46](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24706s)

- **Addresses:** Explains the necessity of positional embeddings.

- **Answer:** Jorge explains that standard attention mechanisms are invariant to the order of the input; therefore, positional embeddings are required to inject spatial information back into the model when processing sequences, and they must match the dimensionality of the input embeddings to be combined.



**Answer status:** Fully answered



7. Efficient Image Patching
**Question**




- **Speaker:** Audience member

- **Start:** [06:53:06](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24786s)

- **End:** [06:53:45](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24825s)

- **Question:** Can you feed images in a way that takes semantic components into account, making the patching process more efficient rather than just using regular patches?



**Answer**


**Response segment 1**




- **Speaker:** Jorge

- **Start:** [06:53:50](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24830s)

- **End:** [06:54:27](https://www.youtube.com/watch?v=8s78UMK_jdI&t=24867s)

- **Addresses:** Addresses semantic patching efficiency.

- **Answer:** Jorge notes that while segmentation-based approaches have been tried to build graphs on semantic segments, they often face complexity trade-offs where simple, regular patches combined with large amounts of data yield similar or better performance.



**Answer status:** Fully answered