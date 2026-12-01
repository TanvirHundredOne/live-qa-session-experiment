Questions and Answers During the Video
1. What does it take to train a good LLM?
**Question**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:01:08](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=68s)

- **End:** [00:01:13](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=73s)

- **Question:** What does it take to train a good LLM?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:04:07](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=247s)

- **End:** [00:05:16](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=316s)

- **Addresses:** The fundamental requirements for training an LLM.

- **Answer:** The speaker identifies three core pillars: having a good model architecture (Transformers, Mamba, or Mixture of Experts), sufficient compute (GPUs), and high-quality training data, which she emphasizes as the most critical backbone distinguishing high-performing models.



**Answer status:** Fully answered



2. How much data do we need, where can we get it, and how do we clean it?
**Question**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:05:20](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=320s)

- **End:** [00:05:43](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=343s)

- **Question:** How do we get good training data? This includes determining how much data is needed, where to find it, and which cleaning or filtering techniques provide the best performance.



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:05:48](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=348s)

- **End:** [00:38:09](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=2289s)

- **Addresses:** Determining data volume, identifying sources, and cleaning/filtering methods.

- **Answer:** The speaker details that data volume is guided by scaling laws (specifically moving from Kaplan to Chinchilla or compute-optimal/inference-aware scaling). Sources include the web (Common Crawl/FineWeb), GitHub (The Stack), and synthetic data. Cleaning involves rule-based filtering, heavy deduplication (exact and near-deduplication), PII removal, and decontamination.



**Answer status:** Fully answered



3. What are the consequences of training AI models on AI-generated synthetic data?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:50:28](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3028s)

- **End:** [00:50:37](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3037s)

- **Question:** What are the consequences of training AI models on AI-generated synthetic data? Do you foresee any problems with this?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:50:54](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3054s)

- **End:** [00:51:38](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3098s)

- **Addresses:** Consequences of using synthetic data in training.

- **Answer:** The speaker identifies two main issues: the potential for enforcing existing model biases and the risk of contamination if the synthetic generation mimics evaluation benchmarks, which can lead to inflated performance metrics.



**Answer status:** Fully answered



4. Does synthetic data closely represent the natural distribution of language?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:50:38](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3038s)

- **End:** [00:50:51](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3051s)

- **Question:** Does synthetic data closely represent the natural distribution of language? I assume some low quality data from humans is necessary for things like learning robustness and so far.



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:51:46](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3106s)

- **End:** [00:53:11](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3191s)

- **Addresses:** Representativeness of synthetic data vs. natural language distribution.

- **Answer:** The speaker confirms that synthetic data may not capture the full, messy reality of web data. Even after heavy curation, adding filtered natural/web data usually provides a performance boost because it captures specific noise and patterns necessary for model robustness.



**Answer status:** Fully answered



5. Is RLHF type preference data more important than unsupervised pre-training data?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:53:15](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3195s)

- **End:** [00:53:23](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3203s)

- **Question:** Is RLHF (Reinforcement Learning from Human Feedback) type preference data more important than unsupervised pre-training data? Should we spend more resources on RLHF data?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:53:29](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3209s)

- **End:** [00:54:10](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3250s)

- **Addresses:** Comparison between RLHF and pre-training data value.

- **Answer:** The speaker explains that unsupervised pre-training is required for base models, while chat assistants require an additional step (instruction tuning). While RLHF is one method, current trends favor instruction tuning using methods like DPO or ORPO, meaning RLHF is not strictly necessary for achieving conversational capabilities.



**Answer status:** Fully answered



6. Does multimodal grounding reduce the need for text-only data?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:54:13](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3253s)

- **End:** [00:54:25](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3265s)

- **Question:** Does multimodal grounding, for example including images and videos along with the text, reduce the need for so much text-only data required to train models?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:54:43](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3283s)

- **End:** [00:55:03](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3303s)

- **Addresses:** The relationship between multimodal data and text volume requirements.

- **Answer:** The speaker notes she has not personally tried this, but observes that current state-of-the-art multimodal models still maintain a significant text portion in their training mix.



**Answer status:** Partially answered



7. Are there any major differences between training text versus code models other than the training data being different?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:55:07](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3307s)

- **End:** [00:55:16](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3316s)

- **Question:** Are there any major differences between training text versus code models other than the training data being different?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:55:19](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3319s)

- **End:** [00:56:14](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3374s)

- **Addresses:** Architectural and procedural differences between training code vs. text models.

- **Answer:** The training pipelines are largely similar. Key differences involve prioritizing specific capabilities like long context support (for IDE assistant use cases) and utilizing inference-speed techniques like GQA (Grouped Query Attention) to ensure models run fast enough for real-time coding environments.



**Answer status:** Fully answered



8. What would you recommend prioritizing if you have a very tiny compute budget for fine-tuning?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:56:17](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3377s)

- **End:** [00:56:28](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3388s)

- **Question:** If you have a very tiny compute budget for example a single GPU, what would you recommend prioritizing, assuming you are fine-tuning a model?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:56:34](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3394s)

- **End:** [00:57:07](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3427s)

- **Addresses:** Advice for low-budget fine-tuning.

- **Answer:** The speaker recommends prioritizing high-quality curated data over quantity, using parameter-efficient fine-tuning (PEFT) methods to inject trainable parameters, and utilizing quantization tools (like Llama.cpp) to deploy on consumer-grade hardware.



**Answer status:** Fully answered



9. Is the optimal amount of training data dependent on the domain and task?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:57:12](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3432s)

- **End:** [00:57:24](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3444s)

- **Question:** I am guessing the optimal amount of training data depends heavily on the domain as well as the task at hand, right?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:57:26](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3446s)

- **End:** [00:58:08](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3488s)

- **Addresses:** Data volume dependency on domain/task.

- **Answer:** The speaker agrees that findings likely vary by domain. She notes that while original Chinchilla findings were tested across code and text, newer research (like DeepSeek) suggests that data quality and specific task domains can significantly alter scaling behaviors, an area she notes is currently underexplored.



**Answer status:** Fully answered



10. What are some of the interesting differences between tokenizing for general-purpose text versus for code generation?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:58:09](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3489s)

- **End:** [00:58:19](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3499s)

- **Question:** What are some of the interesting differences between tokenizing for general-purpose text versus for code generation?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:58:22](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3502s)

- **End:** [00:59:19](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3559s)

- **Addresses:** Tokenization differences between code and text.

- **Answer:** The tokenizer training process is similar. One specific focus for code is handling number splitting and ensuring that the tokenizer is trained on the intended code/text mixture. Most modern LLM tokenizers are now trained on significant portions of code as well as English, making them effective for both domains.



**Answer status:** Fully answered



11. Do the same principles apply for fine-tuning, or would you make different recommendations?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [00:59:22](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3562s)

- **End:** [00:59:33](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3573s)

- **Question:** Do the same principles apply for fine-tuning, or would you make different or additional recommendations?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [00:59:37](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3577s)

- **End:** [01:00:17](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3617s)

- **Addresses:** Applicability of pre-training principles to fine-tuning.

- **Answer:** The speaker notes that fine-tuning requires different considerations; you don't need massive datasets, but rather highly focused data. She references the 'Lima' paper, which showed that instruction tuning on a very small set (e.g., 1,000 samples) can be more effective than training on millions, highlighting the extreme importance of curation during fine-tuning.



**Answer status:** Fully answered



12. What are some considerations to make when publishing very large data sets?
**Question**




- **Speaker:** Moderator/Slido Question

- **Start:** [01:00:20](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3620s)

- **End:** [01:00:33](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3633s)

- **Question:** What are some considerations to make when publishing very large data sets and more nuanced or less known things to be aware of?



**Answer**


**Response segment 1**




- **Speaker:** Loubna Ben Allal

- **Start:** [01:00:36](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3636s)

- **End:** [01:01:17](https://www.youtube.com/watch?v=jm2hyJLFfN8&t=3677s)

- **Addresses:** Best practices for publishing large datasets.

- **Answer:** The speaker advises releasing tools for filtering and documentation to ensure reproducibility. From a governance perspective, she emphasizes respecting licenses and copyright, providing opt-out mechanisms for contributors, and using gating mechanisms if the data contains sensitive information.



**Answer status:** Fully answered