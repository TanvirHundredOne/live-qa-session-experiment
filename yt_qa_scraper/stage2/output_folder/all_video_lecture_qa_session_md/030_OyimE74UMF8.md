Questions and Answers During the Video
1. Technical implementation of dynamic chunking
**Question**




- **Speaker:** Audience member (PhD student)

- **Start:** [00:59:20](https://www.youtube.com/watch?v=OyimE74UMF8&t=3560s)

- **End:** [00:59:44](https://www.youtube.com/watch?v=OyimE74UMF8&t=3584s)

- **Question:** How do you feed the sequence into the model when the chunks can vary dynamically, since you don't have a set dictionary like a traditional tokenizer?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu

- **Start:** [01:00:46](https://www.youtube.com/watch?v=OyimE74UMF8&t=3646s)

- **End:** [01:02:10](https://www.youtube.com/watch?v=OyimE74UMF8&t=3730s)

- **Addresses:** Technical mechanism of embedding and chunking.

- **Answer:** The model operates on a base vocabulary (like bytes, size 256) instead of a lookup table. The sequence passes through an encoder, resulting in embeddings. The routing mechanism decides where the chunk boundaries are, and the model simply pulls over the relevant embeddings for those chunks, bypassing the need for a fixed dictionary.



**Answer status:** Fully answered



2. Using SSMs for memory management
**Question**




- **Speaker:** Audience member (PhD student)

- **Start:** [00:59:46](https://www.youtube.com/watch?v=OyimE74UMF8&t=3586s)

- **End:** [01:00:39](https://www.youtube.com/watch?v=OyimE74UMF8&t=3639s)

- **Question:** What is your perspective on using state space models (SSMs) to curate more efficient memories or to act as a buffer for an attention-based model, potentially extending the total amount of information the model can access?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu

- **Start:** [01:02:10](https://www.youtube.com/watch?v=OyimE74UMF8&t=3730s)

- **End:** [01:03:45](https://www.youtube.com/watch?v=OyimE74UMF8&t=3825s)

- **Addresses:** Use of SSMs to aid long-context modeling.

- **Answer:** While acknowledging the brain analogy is coarse, the speaker suggests that chunking and compression are effective for creating hierarchical abstractions. He posits that using architectures like H-Net to compress long contexts into high-level summaries could allow an inner model to attend over fewer, more meaningful representations, which is a direct inspiration for his work.



**Answer status:** Fully answered



3. Comparison of model performance on smaller scales
**Question**




- **Speaker:** Moderator (reading online question)

- **Start:** [01:03:47](https://www.youtube.com/watch?v=OyimE74UMF8&t=3827s)

- **End:** [01:04:00](https://www.youtube.com/watch?v=OyimE74UMF8&t=3840s)

- **Question:** Do SSMs outperform Transformers in data-constrained or small language model settings given their different inductive biases?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu

- **Start:** [01:04:00](https://www.youtube.com/watch?v=OyimE74UMF8&t=3840s)

- **End:** [01:04:47](https://www.youtube.com/watch?v=OyimE74UMF8&t=3887s)

- **Addresses:** Relative efficacy of SSMs versus Transformers in smaller-scale models.

- **Answer:** The speaker states he doesn't have a definitive answer but notes that in recent "parameter golf" challenges involving very small models, including some attention layers within the architecture remains critical for performance, suggesting a hybrid approach is still favored.



**Answer status:** Partially answered



4. Interpretability of SSMs vs. Attention
**Question**




- **Speaker:** Moderator (reading online question)

- **Start:** [01:04:49](https://www.youtube.com/watch?v=OyimE74UMF8&t=3889s)

- **End:** [01:04:59](https://www.youtube.com/watch?v=OyimE74UMF8&t=3899s)

- **Question:** Is there a work or proxy for interpretability in SSMs similar to attention maps in Transformers?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu

- **Start:** [01:04:59](https://www.youtube.com/watch?v=OyimE74UMF8&t=3899s)

- **End:** [01:06:17](https://www.youtube.com/watch?v=OyimE74UMF8&t=3977s)

- **Addresses:** Interpretability methods for SSMs.

- **Answer:** There is no direct analog to an attention matrix, but there is a mathematical correspondence between some SSM flavors and linear attention. One can visualize dependencies between tokens that act as an attention-like proxy, which reveals that while attention can be sparse, SSMs tend to represent information in a more diffuse, compressed state.



**Answer status:** Fully answered