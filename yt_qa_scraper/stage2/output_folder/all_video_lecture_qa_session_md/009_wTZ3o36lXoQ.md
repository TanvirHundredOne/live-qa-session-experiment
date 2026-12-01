Questions and Answers During the Video
1. Clarification on Latent Query Mechanism
**Question**




- **Speaker:** Audience member

- **Start:** [00:12:56](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=776s)

- **End:** [00:13:35](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=815s)

- **Question:** How does it work to have a query matrix that is smaller than the input when we no longer have a direct one-to-one mapping between the original input tokens and the query, and doesn't that cause a problem when computing attention scores?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:13:35](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=815s)

- **End:** [00:14:14](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=854s)

- **Addresses:** The mechanism and potential issues with the smaller query matrix.

- **Answer:** Instead of comparing every point to every other point, you have a smaller set of "cluster centers" (latents) that you compare to each of the input points, reducing the matrix from square to rectangular.



**Response segment 2**




- **Speaker:** Drew Jaegle

- **Start:** [00:14:15](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=855s)

- **End:** [00:14:42](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=882s)

- **Addresses:** The nature of the learning process for these queries.

- **Answer:** You learn a bunch of supplementary points that are maximally similar to a subset of the inputs; the network learns which tokens belong to which clusters.



**Answer status:** Fully answered.



2. Hard Attention vs. Learned Latents
**Question**




- **Speaker:** Audience member

- **Start:** [00:14:43](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=883s)

- **End:** [00:14:58](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=898s)

- **Question:** Is this essentially performing "hard attention" where you select specific points you think are similar?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:14:58](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=898s)

- **End:** [00:15:18](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=918s)

- **Addresses:** Comparison between hard attention and the Perceiver mechanism.

- **Answer:** They are related, but the latents live in an abstract space and are learned rather than assigned one-to-one to input points.



**Answer status:** Fully answered.



3. Nature of the Latent Array
**Question**




- **Speaker:** Audience member

- **Start:** [00:15:22](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=922s)

- **End:** [00:15:48](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=948s)

- **Question:** Are the indices in the diagram mapping from input tokens to an N x D matrix, or are they something else?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:15:48](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=948s)

- **End:** [00:16:07](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=967s)

- **Addresses:** Clarification on the input latent array structure.

- **Answer:** No, it functions as a learned set of weights, similar to learned position encodings; it is not conditioned on anything, it is just a set of weights.



**Answer status:** Fully answered.



4. Understanding Latent Transformer Operations
**Question**




- **Speaker:** Audience member

- **Start:** [00:23:11](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1391s)

- **End:** [00:23:49](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1429s)

- **Question:** Is the latent transformer basically full self-attention, and why is the latent array flowing into the cross-attention in parallel to the query?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:23:28](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1408s)

- **End:** [00:23:32](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1412s)

- **Addresses:** Nature of the latent transformer.

- **Answer:** The latent transformer is a fully self-attentional transformer.



**Response segment 2**




- **Speaker:** Drew Jaegle

- **Start:** [00:23:51](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1431s)

- **End:** [00:24:09](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1449s)

- **Addresses:** Flow of the latent array in the diagram.

- **Answer:** The parallel flow depicts the residual connection; the cross-attention itself has attention, a residual connection, and an MLP.



**Answer status:** Fully answered.



5. Reliance on Residual Connections
**Question**




- **Speaker:** Audience member

- **Start:** [00:25:04](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1504s)

- **End:** [00:25:16](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1516s)

- **Question:** How reliant are the sequential cross-attention layers on the residual connections?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:25:19](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1519s)

- **End:** [00:26:12](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1572s)

- **Addresses:** The importance of residual connections in the architecture.

- **Answer:** The initial cross-attention doesn't rely heavily on them, but they are essential when using repeated cross-attention in an iterative structure because the query is conditioned on the full state of the architecture so far.



**Answer status:** Fully answered.



6. Understanding Positional Embeddings
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:34](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1714s)

- **End:** [00:28:46](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1726s)

- **Question:** Are the differences between the rows in the ImageNet table based on using 2D versus 1D position embeddings?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:28:47](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1727s)

- **End:** [00:29:19](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1759s)

- **Addresses:** Comparison of positional encoding strategies.

- **Answer:** Yes, one version uses learned 1D positional encodings (no information about spatial structure), while the other uses detailed 2D Fourier-based positional encodings.



**Answer status:** Fully answered.



7. Sampling Frequency Choices
**Question**




- **Speaker:** Audience member

- **Start:** [00:29:22](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1762s)

- **End:** [00:30:06](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1806s)

- **Question:** Why sample frequencies from 1 up to the Nyquist frequency instead of from the Nyquist frequency to a very high frequency?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:30:08](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1808s)

- **End:** [00:30:31](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1831s)

- **Addresses:** Reasoning behind frequency sampling strategy.

- **Answer:** The maximum frequency must be the Nyquist frequency to avoid aliasing; anything higher would not be resolvable in pixel space. Sampling from 1 upwards provides oscillations covering the full range of non-aliased signals.



**Answer status:** Fully answered.



8. Positional Embeddings Definition
**Question**




- **Speaker:** Audience member

- **Start:** [00:32:05](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1925s)

- **End:** [00:32:20](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1940s)

- **Question:** Can you explain what a positional embedding is?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:32:35](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=1955s)

- **End:** [00:33:28](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2008s)

- **Addresses:** Definition of positional embeddings.

- **Answer:** A positional embedding is a feature added to an input point to indicate its location within the input sequence or structure (e.g., 1D for text, 2D for images), helping the network learn structural relationships.



**Answer status:** Fully answered.



9. Structural Assumptions and Dimensionality
**Question**




- **Speaker:** Audience member

- **Start:** [00:34:25](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2065s)

- **End:** [00:34:57](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2097s)

- **Question:** Wouldn't the dimensionality of the position encoding inherently give away the nature of the input (e.g., 1D for text vs 3D for video), countering the claim of making no structural assumptions?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:35:04](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2104s)

- **End:** [00:36:08](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2168s)

- **Addresses:** Validity of concerns regarding architectural assumptions.

- **Answer:** You are correct; learned position encodings are the most "pure" approach, but in practice, exploiting structural information is helpful. The goal is to move toward relying on it less.



**Answer status:** Fully answered.



10. Research Direction: Attention vs. Convolutions
**Question**




- **Speaker:** Audience member

- **Start:** [00:36:13](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2173s)

- **End:** [00:38:15](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2295s)

- **Question:** There's a trend in vision transformers to use convolutions in the last layers to address scaling—do you think the Perceiver's approach of replacing self-attention is better, or is there a reason research should go in one direction or the other?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:38:15](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2295s)

- **End:** [00:39:04](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2344s)

- **Addresses:** Comparing architectural strategies for efficiency vs. generality.

- **Answer:** Computer vision research focuses on domain-specific efficiency, which is important. The Perceiver aim is to remain as general as possible, which is critical for domains (like event cameras or protein modeling) where we don't have the right convolutional inductive biases.



**Answer status:** Fully answered.



11. Hierarchical Attention Possibility
**Question**




- **Speaker:** Audience member

- **Start:** [00:39:06](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2346s)

- **End:** [00:39:26](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2366s)

- **Question:** What happens if you replace the self-attention in those layers with cross-attention—is it feasible?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:39:28](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2368s)

- **End:** [00:39:45](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=2385s)

- **Addresses:** Feasibility of hierarchical cross-attention.

- **Answer:** You could make it hierarchical, but we haven't gotten that working yet; there might be a right way to do it that we haven't figured out.



**Answer status:** Fully answered.



12. Optical Flow Metrics
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:11](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3191s)

- **End:** [00:53:26](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3206s)

- **Question:** Were the optical flow metrics shared in the table from different datasets or were they different metrics for the same dataset?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:53:28](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3208s)

- **End:** [00:53:51](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3231s)

- **Addresses:** Explanation of the optical flow benchmarking table.

- **Answer:** These are three different datasets (Sintel clean, Sintel final, and KITTI), all evaluated without fine-tuning after training on synthetic data.



**Answer status:** Fully answered.



13. Optical Flow Ground Truth
**Question**




- **Speaker:** Audience member

- **Start:** [00:54:08](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3248s)

- **End:** [00:54:10](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3250s)

- **Question:** What was the ground truth used to find the endpoint error?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:54:13](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3253s)

- **End:** [00:54:53](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3293s)

- **Addresses:** Source of ground truth data.

- **Answer:** Sintel uses ground truth from 3D CGI data; KITTI uses lidar sensors to compute depths and correspondences. Dense optical flow ground truth is generally very expensive to collect.



**Answer status:** Fully answered.



14. Future of Perceiver Models
**Question**




- **Speaker:** Audience member

- **Start:** [00:56:38](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3398s)

- **End:** [00:56:53](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3413s)

- **Question:** What is the future of Perceiver-like models in the transformer community—will they be used to replace con-nets?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:56:54](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3414s)

- **End:** [00:57:35](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3455s)

- **Addresses:** Outlook on the usage of Perceiver models.

- **Answer:** They are strong candidates for domains where the right inductive bias is unknown. They can also be used in conjunction with conv-nets, but they are obvious choices for multimodal and new domains.



**Answer status:** Fully answered.



15. Bottlenecks and Future Work
**Question**




- **Speaker:** Audience member

- **Start:** [00:57:36](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3456s)

- **End:** [00:57:44](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3464s)

- **Question:** What are the current bottlenecks and what are you working on next?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:57:45](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3465s)

- **End:** [00:58:27](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3507s)

- **Addresses:** Bottlenecks and research directions.

- **Answer:** We don't have a great handle on small-scale data where we cannot recover inductive biases. We are also looking into how to train on multiple modalities at the same time, rather than in isolation.



**Answer status:** Fully answered.



16. Tabular Data Suitability
**Question**




- **Speaker:** Audience member

- **Start:** [00:58:29](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3509s)

- **End:** [00:58:33](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3513s)

- **Question:** Can you also use this for tabular data?



**Answer**


**Response segment 1**




- **Speaker:** Drew Jaegle

- **Start:** [00:58:34](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3514s)

- **End:** [00:58:44](https://www.youtube.com/watch?v=wTZ3o36lXoQ&t=3524s)

- **Addresses:** Applicability to tabular data.

- **Answer:** Effectively, the architecture treats any input data as tabular data, so that is exactly the right way to think about it.



**Answer status:** Fully answered.