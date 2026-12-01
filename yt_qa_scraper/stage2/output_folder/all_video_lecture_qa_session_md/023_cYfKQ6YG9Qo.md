Questions and Answers During the Video
1. Costs of long context windows
**Question**




- **Speaker:** Moderator

- **Start:** [01:08:41](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4121s)

- **End:** [01:08:47](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4127s)

- **Question:** The success of long context windows must come at a cost; what is this cost?



**Answer**


**Response segment 1**




- **Speaker:** Ming Ding

- **Start:** [01:08:48](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4128s)

- **End:** [01:10:06](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4206s)

- **Addresses:** The cost of long context window implementation.

- **Answer:** The primary cost is time consumption during the inference process. The system must run the inference engine for a significantly longer period because processing is split into two phases: a profiling/prefill phase to process the long context, and a decoding phase to generate tokens. However, since most use cases don't require generating long sequences, users can bear the wait time of potentially up to one minute to allow the model to process the long context before it begins answering.



**Answer status:** Fully answered



2. Quality of data vs. model architecture
**Question**




- **Speaker:** Moderator

- **Start:** [01:10:25](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4225s)

- **End:** [01:10:48](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4248s)

- **Question:** Do you agree that the quality of data determines final model performance compared to anything else, and is there still work to be done on architecture, or has attention shifted to data?



**Answer**


**Response segment 1**




- **Speaker:** Ming Ding

- **Start:** [01:10:49](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4249s)

- **End:** [01:12:06](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4326s)

- **Addresses:** The relative importance of data versus architecture in model performance.

- **Answer:** The entire community is currently focused on improving data. Architecture, algorithm, and data are somewhat interchangeable; you can often use data to solve special cases that might otherwise require architectural or algorithmic innovation. High-quality data is more important for many tasks, but general updates to the Transformer architecture remain valuable if they increase the model's capacity to fit the data.



**Answer status:** Fully answered



3. Auto-regressive vs. diffusion in image generation
**Question**




- **Speaker:** Moderator

- **Start:** [01:12:10](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4330s)

- **End:** [01:12:17](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4337s)

- **Question:** Why is the auto-regressive architecture inferior to diffusion for image generation?



**Answer**


**Response segment 1**




- **Speaker:** Ming Ding

- **Start:** [01:12:18](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4338s)

- **End:** [01:15:05](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4505s)

- **Addresses:** Comparison of auto-regressive and diffusion models for image generation.

- **Answer:** The main reason is generation speed. Auto-regressive models are extremely slow because they predict images token by token, whereas diffusion models process the entire image in a few steps of feed-forwarding, making them thousands of times faster for high-resolution images. Additionally, auto-regressive models have difficulty modeling long-range spatial relationships in 2D, as distant pixels are far apart in the sequence, whereas diffusion models see the entire spatial field simultaneously.



**Answer status:** Fully answered



4. Difference between CogAgent and CogVLM
**Question**




- **Speaker:** Moderator

- **Start:** [01:15:10](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4510s)

- **End:** [01:15:15](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4515s)

- **Question:** How is the CogAgent model different from the CogVLM model?



**Answer**


**Response segment 1**




- **Speaker:** Ming Ding

- **Start:** [01:15:16](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4516s)

- **End:** [01:16:21](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4581s)

- **Addresses:** Technical differences between CogAgent and CogVLM.

- **Answer:** CogAgent is fine-tuned from CogVLM, but designed specifically for high-resolution web-browsing and GUI tasks. Because standard CogVLM would have too high a computational cost if extended to the very high resolutions required for small text and icons on web pages, they added a lightweight cross-attention module to CogVLM to create CogAgent, allowing it to handle high resolutions more efficiently.



**Answer status:** Fully answered



5. Video understanding and physical world understanding
**Question**




- **Speaker:** Moderator

- **Start:** [01:16:25](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4585s)

- **End:** [01:16:35](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4595s)

- **Question:** How do you think video understanding will aid AI's ability to have a stronger physical understanding of the world?



**Answer**


**Response segment 1**




- **Speaker:** Ming Ding

- **Start:** [01:16:36](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4596s)

- **End:** [01:18:10](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4690s)

- **Addresses:** The role of video understanding in learning physical rules.

- **Answer:** It is helpful, but currently problematic. We are not using self-supervised learning on raw video/image data; we are using text-image/text-video pairs which are annotated by humans. To learn true physical rules from video, we need to move beyond current methods to find new ways of self-supervised learning that don't rely solely on human-provided annotations.



**Answer status:** Fully answered



6. Tree-structured conversation in VQA
**Question**




- **Speaker:** Moderator

- **Start:** [01:18:15](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4695s)

- **End:** [01:18:27](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4707s)

- **Question:** Are there VQA (Visual Question Answering) tasks that involve multiple turns of conversation in a tree structure similar to a tree of thoughts or beam search?



**Answer**


**Response segment 1**




- **Speaker:** Ming Ding

- **Start:** [01:18:28](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4708s)

- **End:** [01:19:50](https://www.youtube.com/watch?v=cYfKQ6YG9Qo&t=4790s)

- **Addresses:** The potential use of tree structures in VQA tasks.

- **Answer:** While it might be possible, including all relevant context directly into the model's input generally yields better results. Tree-of-thoughts or other structured procedures can be incorporated into the context window, where the language model learns to handle them better than hard-coded beam search methods, which just compare top probabilities.



**Answer status:** Fully answered