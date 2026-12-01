Questions and Answers During the Video
1. Similarity to Meta-Learning
**Question**




- **Speaker:** Audience member

- **Start:** [00:19:35](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1175s)

- **End:** [00:20:11](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1211s)

- **Question:** How does the NPT problem setting differ from meta-learning, given that both involve mapping data points in a dataset to predictions?



**Answer**


**Response segment 1**




- **Speaker:** Jannik

- **Start:** [00:20:12](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1212s)

- **End:** [00:21:56](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1316s)

- **Addresses:** Explains that meta-learning typically involves predicting across multiple datasets whereas their approach focuses on training a single model for a fixed dataset distribution.

- **Answer:** The primary difference is framing; meta-learning focuses on generalizing across different tasks or datasets, while this work is supervised learning within a fixed data distribution.



**Answer status:** Fully answered



2. Clarification on Test Set Usage
**Question**




- **Speaker:** Audience member

- **Start:** [00:20:56](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1256s)

- **End:** [00:21:05](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1265s)

- **Question:** Are you using the same test set to test your trained model?



**Answer**


**Response segment 1**




- **Speaker:** Jannik

- **Start:** [00:21:29](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1289s)

- **End:** [00:21:56](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1316s)

- **Addresses:** Clarifies that the training and test sets come from the same distribution.

- **Answer:** Yes, the training and test sets come from the same distribution, and the task is standard supervised learning.



**Answer status:** Fully answered



3. Handling Different Input Lengths
**Question**




- **Speaker:** Audience member

- **Start:** [00:25:34](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1534s)

- **End:** [00:25:38](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1538s)

- **Question:** How do you handle inputs with different lengths?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:25:39](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1539s)

- **End:** [00:25:52](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1552s)

- **Addresses:** Addresses tabular and image data consistency.

- **Answer:** They have primarily considered tabular and image data where lengths are constant, but padding would be the appropriate method for variable lengths.



**Response segment 2**




- **Speaker:** Jannik

- **Start:** [00:25:56](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1556s)

- **End:** [00:26:07](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1567s)

- **Addresses:** Clarifies column vs row length.

- **Answer:** If the question refers to rows, they do not care about the count; if columns, padding or similar techniques would be used.



**Answer status:** Fully answered



4. Types of Embeddings Used
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:31](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1711s)

- **End:** [00:28:40](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1720s)

- **Question:** What type of embedding do you use, e.g., convolutional filters or linear layers?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:28:48](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1728s)

- **End:** [00:29:34](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=1774s)

- **Addresses:** Explains embedding strategies for tabular and image data.

- **Answer:** For tabular data, they use linear embeddings specific to the attribute (categorical/numerical), and for image data, they used a ResNet-18 encoder, though the specific embedding method is flexible.



**Answer status:** Fully answered



5. Dataset Size Limitations
**Question**




- **Speaker:** Audience member

- **Start:** [00:33:53](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2033s)

- **End:** [00:34:03](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2043s)

- **Question:** Does using the entire dataset as input limit the type of datasets you can use due to size?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:34:04](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2044s)

- **End:** [00:35:00](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2100s)

- **Addresses:** Describes mini-batching approximation.

- **Answer:** They use random mini-batching as an approximation for large datasets. They can handle ~8,000 points without mini-batching, and use batching for datasets as large as 11 million points.



**Answer status:** Fully answered



6. Meaning of 'Plus' in Feature Counts
**Question**




- **Speaker:** Presenter

- **Start:** [00:38:04](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2284s)

- **End:** [00:38:14](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2294s)

- **Question:** On your slide, it says 'features 50 plus'. What does that plus mean?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:38:17](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2297s)

- **End:** [00:39:15](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2355s)

- **Addresses:** Explains the order of magnitude.

- **Answer:** It means approximately 50 features, not an arbitrarily large number, and they believe the specific feature dimension can be scaled by using an MLP embedding if needed.



**Answer status:** Fully answered



7. Clarification of Performance Metrics
**Question**




- **Speaker:** Presenter

- **Start:** [00:39:16](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2356s)

- **End:** [00:39:27](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2367s)

- **Question:** Can you clarify what the numbers on the performance results slide mean? Are they average AUROC/accuracy?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:49:09](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2949s)

- **End:** [00:50:18](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3018s)

- **Addresses:** Explains that the numbers represent relative rankings.

- **Answer:** The numbers are the average relative ranking of the methods across the specific datasets, not the absolute AUROC or accuracy scores.



**Answer status:** Fully answered



8. Comparison to Deep Kernel Learning
**Question**




- **Speaker:** Presenter

- **Start:** [00:42:22](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2542s)

- **End:** [00:42:26](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2546s)

- **Question:** How do you think NPTs perform compared to Deep Kernel Learning (DKL)?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:42:27](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2547s)

- **End:** [00:43:17](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2597s)

- **Addresses:** Distinguishes DKL from NPT mechanisms.

- **Answer:** DKL usually involves learning an MLP independently and then applying a Gaussian Process. NPTs differ by using a parametric attention mechanism to learn the relationships between data points, backpropagating through the entire process.



**Answer status:** Fully answered



9. Potential for Weighted K-NN style Prediction
**Question**




- **Speaker:** Presenter

- **Start:** [00:43:27](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2607s)

- **End:** [00:44:29](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2669s)

- **Question:** Could you improve results by using encoder representations with a K-NN weighted average style attention?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:44:30](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2670s)

- **End:** [00:45:22](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2722s)

- **Addresses:** Explains the goal of learning these relationships end-to-end.

- **Answer:** They aim to avoid tuning fixed kernels or predictive methods. They are interested in whether NPTs can learn these relational lookups automatically via backpropagation, which is confirmed by their interventional experiments.



**Answer status:** Fully answered



10. Understanding Stochastic Target Masking
**Question**




- **Speaker:** Presenter

- **Start:** [00:45:34](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2734s)

- **End:** [00:45:49](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2749s)

- **Question:** Could you clarify how stochastic target masking works at test time?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:45:50](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2750s)

- **End:** [00:45:52](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2752s)

- **Addresses:** Confirms the mechanism.

- **Answer:** At test time, they append test examples to the existing data and perform the same masking process.



**Answer status:** Fully answered



11. Does Target Masking Allow Cheating?
**Question**




- **Speaker:** Presenter

- **Start:** [00:47:31](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2851s)

- **End:** [00:47:37](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2857s)

- **Question:** Doesn't allowing the model to see target values at input time allow it to cheat?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [00:47:39](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2859s)

- **End:** [00:48:38](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=2918s)

- **Addresses:** Clarifies the backpropagation constraints.

- **Answer:** They never backpropagate the loss on data visible to the model as input. The model cannot cheat because the objective only computes loss on the masked portions.



**Answer status:** Fully answered



12. Comparison to Graph Neural Networks
**Question**




- **Speaker:** Presenter

- **Start:** [01:01:52](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3712s)

- **End:** [01:02:18](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3738s)

- **Question:** This seems similar to Graph Neural Networks where each data point is a node in a fully connected graph. What are the differences?



**Answer**


**Response segment 1**




- **Speaker:** Jannik

- **Start:** [01:02:19](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3739s)

- **End:** [01:03:00](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3780s)

- **Addresses:** Notes similarities and differences.

- **Answer:** They are similar, but a key difference is that NPTs discover the relational structure (the fully connected graph), whereas many GNNs assume it is given.



**Response segment 2**




- **Speaker:** Neil

- **Start:** [01:03:04](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3784s)

- **End:** [01:03:36](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3816s)

- **Addresses:** Mentions related literature.

- **Answer:** Their approach is related to neural relational inference, where message passing attempts to learn edges, which is similar to using attention to approximate relationships.



**Answer status:** Fully answered



13. Generalization to Other Modalities
**Question**




- **Speaker:** Presenter

- **Start:** [01:03:39](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3819s)

- **End:** [01:03:47](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3827s)

- **Question:** Can you use NPTs for other modalities like language?



**Answer**


**Response segment 1**




- **Speaker:** Neil

- **Start:** [01:03:51](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3831s)

- **End:** [01:04:17](https://www.youtube.com/watch?v=zejXBg-2Vpk&t=3857s)

- **Addresses:** Explains that tabular data is a generalization.

- **Answer:** Yes, they view tabular data as a generalization of other types like language (where padding handles variable length), and their architecture is extensible to other domains.



**Answer status:** Fully answered