Questions and Answers During the Video
1. Why do language models work so well?
**Question**




- **Speaker:** Jason Wei

- **Start:** [00:00:56](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=56s)

- **End:** [00:01:11](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=71s)

- **Question:** Why do language models work so well?



**Answer**


**Response segment 1**




- **Speaker:** Jason Wei

- **Start:** [00:01:14](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=74s)

- **End:** [00:02:18](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=138s)

- **Addresses:** The speaker addresses the question by suggesting that manual inspection of data is an extremely helpful tool to understand this, sharing an anecdote from his previous experience with a lung cancer classifier.

- **Answer:** The speaker emphasizes the utility of manually inspecting data as a way to understand the performance of models, moving beyond purely abstract explanations.



**Answer status:** Partially answered (The speaker frames this as an introductory question to be explored throughout his talk).



2. How to differentiate between good and bad data?
**Question**




- **Speaker:** Audience member

- **Start:** [00:26:13](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1573s)

- **End:** [00:26:27](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1587s)

- **Question:** During pre-training, how do you differentiate between good data and bad data?



**Answer**


**Response segment 1**




- **Speaker:** Jason Wei

- **Start:** [00:26:28](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1588s)

- **End:** [00:26:43](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1603s)

- **Addresses:** The speaker addresses the process of data quality management.

- **Answer:** You don't really have a perfect way to differentiate, but you should aim to train only on good data by looking at your data sources and filtering out data that is not from a reliable source.



**Answer status:** Fully answered.



3. What causes emergent behavior in the model?
**Question**




- **Speaker:** Audience member

- **Start:** [00:26:45](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1605s)

- **End:** [00:27:10](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1630s)

- **Question:** Can you give the intuition behind the emergent behavior or why tail knowledge starts to develop? What in the model itself is causing that?



**Answer**


**Response segment 1**




- **Speaker:** Jason Wei

- **Start:** [00:27:25](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1645s)

- **End:** [00:27:59](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1679s)

- **Addresses:** The speaker addresses the architectural causes of emergent properties and knowledge capacity.

- **Answer:** It is related to the size of the model. More layers allow encoding more complex functions, and more breadth (parameters) allows encoding more facts about the world, making retrieval or repetition easier.



**Answer status:** Fully answered.



4. Did you notice anything about the loss that suggested emergence?
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:06](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1686s)

- **End:** [00:28:28](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1708s)

- **Question:** When looking at the 33% of problems in BIG-bench that turned out to be emergent, did you notice anything about the loss in the flat portion that suggested they would eventually become emergent?



**Answer**


**Response segment 1**




- **Speaker:** Jason Wei

- **Start:** [00:28:31](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1711s)

- **End:** [00:29:02](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1742s)

- **Addresses:** The speaker addresses whether there were early indicators of emergent tasks in the loss curves.

- **Answer:** There was nothing noticed in the loss that hinted at future emergence; it is tough because the loss typically improves smoothly before spiking suddenly, and you often lack the intermediate data points for a specific model size to see it coming.



**Answer status:** Fully answered.



5. What are the biggest bottlenecks for current LLMs?
**Question**




- **Speaker:** Moderator (reading online question)

- **Start:** [00:29:12](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1752s)

- **End:** [00:29:23](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1763s)

- **Question:** What do you think are the biggest bottlenecks for current large language models—is it data quality, amount of compute, or something else?



**Answer**


**Response segment 1**




- **Speaker:** Jason Wei

- **Start:** [00:29:25](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1765s)

- **End:** [00:29:43](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1783s)

- **Addresses:** The speaker addresses scaling bottlenecks.

- **Answer:** Based on the scaling laws paradigm, increasing data and model size is expected to yield better performance, and the industry will continue to increase those aspects.



**Answer status:** Fully answered.



6. Are emergent abilities a mirage?
**Question**




- **Speaker:** Moderator (reading online question)

- **Start:** [00:29:45](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1785s)

- **End:** [00:29:52](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1792s)

- **Question:** Are the emergent abilities of large language models a mirage?



**Answer**


**Response segment 1**




- **Speaker:** Jason Wei

- **Start:** [00:29:53](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1793s)

- **End:** [00:30:17](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1817s)

- **Addresses:** The speaker addresses skepticism regarding emergent abilities.

- **Answer:** The speaker encourages reading the relevant paper to decide, noting that while results can look different if metrics are changed, he believes the language model abilities are real and not a mirage.



**Answer status:** Fully answered.



7. How long will the Mixture of Experts stay for new LLMs?
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:04](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4024s)

- **End:** [01:07:18](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4038s)

- **Question:** What are your thoughts on the mixture of experts structure, and how long do you think it is going to stay for new large language models?



**Answer**


**Response segment 1**




- **Speaker:** Hyung Won Chung

- **Start:** [01:07:19](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4039s)

- **End:** [01:07:44](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4064s)

- **Addresses:** The speaker addresses the longevity of the MoE architecture.

- **Answer:** The speaker apologizes for not being able to share details regarding specific future architectures and skips answering the MoE question directly.



**Answer status:** No answer found.



8. Can parameter sharing be interpreted as less structure?
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:46](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4066s)

- **End:** [01:08:03](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4083s)

- **Question:** Regarding the changes like parameter sharing and bidirectional attention, can they not be interpreted as less structure or less freedom for the model to learn?



**Answer**


**Response segment 1**




- **Speaker:** Hyung Won Chung

- **Start:** [01:08:04](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4084s)

- **End:** [01:09:03](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4143s)

- **Addresses:** The speaker clarifies his definition of "structure" in the context of model architectures.

- **Answer:** It is subjective, but he views encoder-decoder models as more complicated with more assumptions (like the input and target being fundamentally different). He argues that treating inputs and targets as sequences in a unified way (as done in decoder-only models) is actually simpler, even if someone else might view it as having less freedom.



**Answer status:** Fully answered.



9. What are your thoughts on state space models like Mamba?
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:05](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4145s)

- **End:** [01:09:18](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4158s)

- **Question:** Do you have any thoughts on recent state space models like Mamba and how that fits into the paradigm of less structure and more reliability?



**Answer**


**Response segment 1**




- **Speaker:** Hyung Won Chung

- **Start:** [01:09:19](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4159s)

- **End:** [01:09:59](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4199s)

- **Addresses:** The speaker addresses the role of alternative architectures.

- **Answer:** Architecture doesn't change things too much in his view. He thinks multimodality might present new challenges where current Transformer structures become a bottleneck, but for now, Transformers have done a good job.



**Answer status:** Fully answered.



10. What do you think about invariances for computer vision?
**Question**




- **Speaker:** Audience member

- **Start:** [01:10:01](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4201s)

- **End:** [01:10:44](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4244s)

- **Question:** What do you think about invariances for computer vision, specifically in terms of the complexities of self-learning? Does removing causal/bidirectional attention remove permutation invariance?



**Answer**


**Response segment 1**




- **Speaker:** Hyung Won Chung

- **Start:** [01:10:59](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4259s)

- **End:** [01:11:57](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4317s)

- **Addresses:** The speaker addresses inductive biases and invariances in computer vision.

- **Answer:** He does not like the emphasis on human-inspired invariances (like translation invariance in CNNs), as he believes they might hinder models from learning more general concepts. He is not worried about losing such structures and suggests that if a model performs better without them, that is acceptable.



**Answer status:** Fully answered.



11. What are big inductive biases currently that we can let go of?
**Question**




- **Speaker:** Audience member

- **Start:** [01:11:58](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4318s)

- **End:** [01:12:18](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4338s)

- **Question:** What are some big inductive biases currently that you think are big blocks that we can release or let go of?



**Answer**


**Response segment 1**




- **Speaker:** Hyung Won Chung

- **Start:** [01:12:37](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4357s)

- **End:** [01:14:32](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4472s)

- **Addresses:** The speaker addresses his view on the current limitations of model architecture and training objectives.

- **Answer:** Architecture is not the current bottleneck; rather, the current maximum likelihood estimation objective—treating one target as the only "correct" answer—is something he finds uncomfortable. He points to RLHF as an example of moving towards a learned reward model that acts as a less rigid objective function.



**Answer status:** Fully answered.



12. Can we rely on compute scaling if Moore's Law is ending?
**Question**




- **Speaker:** Audience member

- **Start:** [01:14:39](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4479s)

- **End:** [01:15:15](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4515s)

- **Question:** Since Moore's Law is ending, can we rely on the compute demands and scaling that we have been looking at to project the future?



**Answer**


**Response segment 1**




- **Speaker:** Hyung Won Chung

- **Start:** [01:15:16](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4516s)

- **End:** [01:16:55](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4615s)

- **Addresses:** The speaker addresses the future of compute and AI progress in the absence of traditional hardware scaling.

- **Answer:** He acknowledges Moore's Law is slowing down, but expects we will simply need to do better in chip design and eventually use machines to design those chips, remaining optimistic that progress will continue.



**Answer status:** Fully answered.