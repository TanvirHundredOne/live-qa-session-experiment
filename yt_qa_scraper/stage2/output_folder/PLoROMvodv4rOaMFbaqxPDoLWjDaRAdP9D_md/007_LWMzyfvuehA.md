Questions and Answers During the Video
1. Linear interaction distance in attention networks
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:09:09](https://www.youtube.com/watch?v=LWMzyfvuehA&t=549s)

- **End:** [00:09:26](https://www.youtube.com/watch?v=LWMzyfvuehA&t=566s)

- **Question:** With the linear interaction distance issue, wasn't that the point of the attention network? Can't we use something with attention during the training of the cells that depend more on each other to work our way around it?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:09:26](https://www.youtube.com/watch?v=LWMzyfvuehA&t=566s)

- **End:** [00:09:46](https://www.youtube.com/watch?v=LWMzyfvuehA&t=586s)

- **Addresses:** The efficacy of attention to resolve linear interaction and parallelization issues.

- **Answer:** While the intuition is correct that attention helps, it does not solve the paralyzability problem associated with recurrence. The subsequent lecture content will focus on purely attention-based methods, removing the recurrence entirely.



**Answer status:** Fully answered



2. Query/Key dot product identity
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:19:26](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1166s)

- **End:** [00:19:48](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1188s)

- **Question:** Does the query of the word dotted with the key by itself look like identity, or do they look at these things in particular?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:19:50](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1190s)

- **End:** [00:20:46](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1246s)

- **Addresses:** The necessity of learning Q and K matrices for self-attention.

- **Answer:** It is learned in practice whether to look at oneself. If Q and K were just identity matrices, it would be a dot product with oneself. By parameterizing them as Q and K, the model has the flexibility to learn to look at itself or not, rather than being forced to default to the identity.



**Answer status:** Fully answered



3. Practical limitations of sequence length
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:27:28](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1648s)

- **End:** [00:27:46](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1666s)

- **Question:** In practice, do we typically just make n large enough that we don't run into the issue of having something that could be input longer than n?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:27:47](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1667s)

- **End:** [00:28:44](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1724s)

- **Addresses:** Handling sequence length constraints.

- **Answer:** No, it remains a significant problem even in large language models. The self-attention operation is quadratic in sequence length (O(N^2)), creating a memory budget constraint. While some models handle longer sequences, current limits often restrict inputs to around 4,000 tokens.



**Answer status:** Fully answered



4. Understanding position representation vectors
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:28:48](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1728s)

- **End:** [00:29:40](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1780s)

- **Question:** How do you know that the P matrix that you've learned is representing position as opposed to anything else?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:28:56](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1736s)

- **End:** [00:29:40](https://www.youtube.com/watch?v=LWMzyfvuehA&t=1780s)

- **Addresses:** Verification that the learned matrix encodes position.

- **Answer:** The P matrix is added to the X embedding matrix, and the words appearing at each index change, but the P matrix is static at every index for every gradient update. Since nothing else in the data co-occurs consistently at those indices, the model learns the position index implicitly.



**Answer status:** Fully answered



5. Masking and machine translation
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:37:31](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2251s)

- **End:** [00:37:40](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2260s)

- **Question:** I understand why we want to mask the future for language models, but how does it apply to machine translation?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:37:43](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2263s)

- **End:** [00:39:07](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2347s)

- **Addresses:** Application of masking in machine translation tasks.

- **Answer:** For the encoder in a machine translation task, you do not use masking because the model needs full access to the source sentence. However, for the decoder that generates the target sentence tokens one by one, you must use masking to prevent the model from looking at the future tokens during training.



**Answer status:** Fully answered



6. Multi-head specialization
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:43:56](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2636s)

- **End:** [00:44:11](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2651s)

- **Question:** If we have two separate sets of weights, how do we ensure that they learn different things?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:44:12](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2652s)

- **End:** [00:45:11](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2711s)

- **Addresses:** Mechanisms for head diversity.

- **Answer:** We do not explicitly ensure they learn different things, but in practice, they do. Just as with dimensions in feed-forward layers, the lack of symmetry allows heads to specialize. There is some redundancy, but empirically, multi-head attention performs significantly better than single-head.



**Answer status:** Fully answered



7. Consistency of head information
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:55:14](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3314s)

- **End:** [00:55:30](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3330s)

- **Question:** Have there been studies to see if information in one of the sets of attention scores is consistent and related to each other?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:55:31](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3331s)

- **End:** [00:56:19](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3379s)

- **Addresses:** Interpretability of attention heads.

- **Answer:** Yes, there is significant research in interpretability analyzing the mechanistic roles of heads, such as learning syntactic dependencies or global context. However, it is a nuanced area because in deep networks, it is unclear what a head is truly focusing on once it has incorporated context from previous layers.



**Answer status:** Fully answered



8. Layer normalization statistics sharing
**Question**




- **Speaker:** Unknown audience member

- **Start:** [01:05:06](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3906s)

- **End:** [01:05:46](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3946s)

- **Question:** If I have five words in the sequence, do I normalize by aggregating the statistics across all five words, or do it independently for each word?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [01:05:22](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3922s)

- **End:** [01:06:37](https://www.youtube.com/watch?v=LWMzyfvuehA&t=3997s)

- **Addresses:** Implementation of layer normalization.

- **Answer:** You do not share statistics across the five words; each word is done independently. Additionally, you do not share statistics across the batch, as layer normalization was specifically designed as a replacement for batch normalization to avoid dependencies between training examples.



**Answer status:** Fully answered



9. Variable length inputs
**Question**




- **Speaker:** Unknown audience member

- **Start:** [01:07:47](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4067s)

- **End:** [01:08:00](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4080s)

- **Question:** How do these models handle variable length inputs?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [01:08:01](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4081s)

- **End:** [01:09:18](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4158s)

- **Addresses:** Handling variable length inputs in practice.

- **Answer:** Inputs are typically padded to a constant maximum length for GPU processing. To avoid attending to future tokens or noise, you mask out the pad tokens (setting attention scores to negative infinity) just like the masking used for future tokens.



**Answer status:** Fully answered



10. Extracting Q, K, and V from output
**Question**




- **Speaker:** Unknown audience member

- **Start:** [01:10:57](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4257s)

- **End:** [01:11:17](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4277s)

- **Question:** How do we get the keys and values separated from the output because we collapsed those into the single output?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [01:11:22](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4282s)

- **End:** [01:12:05](https://www.youtube.com/watch?v=LWMzyfvuehA&t=4325s)

- **Addresses:** How Q, K, V are derived in subsequent layers.

- **Answer:** The output for each word is a weighted average of the value vectors, but for the next layer of self-attention, you apply a new learned weight matrix transformation (Key, Query, and Value matrices) to the output of the previous layer.



**Answer status:** Fully answered