Questions and Answers During the Video
1. Technical Check
**Question**




- **Speaker:** Unknown speaker (LxMLS organizer)

- **Start:** [00:00:07](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=7s)

- **End:** [00:00:10](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=10s)

- **Question:** Are we good?



**Answer**


**Response segment 1**




- **Speaker:** Unknown speaker

- **Start:** [00:00:12](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=12s)

- **End:** [00:00:12](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=12s)

- **Addresses:** 1

- **Answer:** Affirmative response (vocalized).



**Answer status:** Fully answered



2. Audio Confirmation
**Question**




- **Speaker:** Beidi Chen (Presenter)

- **Start:** [00:00:51](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=51s)

- **End:** [00:00:52](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=52s)

- **Question:** Everybody can hear me right?



**Answer**


**Response segment 1**




- **Speaker:** Unknown speaker (Audience)

- **Start:** [00:00:58](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=58s)

- **End:** [00:00:59](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=59s)

- **Addresses:** 2

- **Answer:** Affirmative response (vocalized).



**Answer status:** Fully answered



3. Hallucinations in Reasoning Traces
**Question**




- **Speaker:** Audience member

- **Start:** [00:46:37](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=2797s)

- **End:** [00:47:06](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=2826s)

- **Question:** When you do the test time scaling, there's the notion that there's some kind of these reasoning traces. How much of hallucinations are an issue for that because I would imagine that if you have like some small details hallucinated then quite a lot goes to garbage. What do you do about that?



**Answer**


**Response segment 1**




- **Speaker:** Beidi Chen (Presenter)

- **Start:** [00:47:08](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=2828s)

- **End:** [00:50:14](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3014s)

- **Addresses:** 3

- **Answer:** She explains that models have capabilities they learn via RL tuning. When looking at traces (like DeepSeek R1), some are not reasoning as expected; they might generate random things or hit the right answer by coincidence or by using internal knowledge/memorized information even if the explicit reasoning path is incorrect. She leans towards the idea that models perform internal computation not always reflected in tokens, though acknowledging hallucinations are an issue.



**Answer status:** Partially answered



4. Information Security and AI
**Question**




- **Speaker:** Audience member (Wu)

- **Start:** [00:50:16](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3016s)

- **End:** [00:50:41](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3041s)

- **Question:** I know works makes the modeling more effective and faster better. But there are some user such as the hacker. How do you think about the information security, the relationship between the information secret and your work?



**Answer**


**Response segment 1**




- **Speaker:** Beidi Chen (Presenter)

- **Start:** [00:50:43](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3043s)

- **End:** [00:52:04](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3124s)

- **Addresses:** 4

- **Answer:** She discusses working on benchmarks like SWE-bench to evaluate retrieval agents for bug fixing. She mentions they are actively researching ways to attack these models (e.g., triggering the model to insert malicious code). She concludes that safety and code security will be a massive problem as model capabilities grow because they are vulnerable to exploitation.



**Answer status:** Fully answered



5. Diminishing Returns and Inverse Scaling
**Question**




- **Speaker:** Audience member

- **Start:** [00:52:11](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3131s)

- **End:** [00:52:58](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3178s)

- **Question:** Antropic released a paper last week called inverse scaling in test time compute in which they showed that if you put too much test time compute in some tasks, it can actually lead to lower accuracies. Do you think that for test time computing this is different? For example, is there some optimal amount of flops that we should use or that this is not really what's happening?



**Answer**


**Response segment 1**




- **Speaker:** Beidi Chen (Presenter)

- **Start:** [00:53:02](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3182s)

- **End:** [00:56:49](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3409s)

- **Addresses:** 5

- **Answer:** She agrees that more compute is not always better, as models need to balance memorization and generalization. She confirms it depends on the task regime: some tasks are naturally information-dense (e.g., 88k token proofs) and require long sequences, while others do not. She believes the intelligent part is for the model to decide when to think and when not to.



**Answer status:** Fully answered



6. Multiverse Model Mechanics
**Question**




- **Speaker:** Audience member

- **Start:** [00:56:56](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3416s)

- **End:** [00:57:31](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3451s)

- **Question:** I wanted to ask about the multiverse model and how it works exactly. It seems like you sort of parallelize several LLMs. Could you just explain a bit more how that works? Is that what you're doing and like fine-tuning with a specific parallelized mode?



**Answer**


**Response segment 1**




- **Speaker:** Beidi Chen (Presenter)

- **Start:** [00:57:33](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3453s)

- **End:** [00:58:45](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3525s)

- **Addresses:** 6

- **Answer:** She clarifies that it is not a mix of multiple models, but a single model trained end-to-end to generate tokens as a tree or graph. It decides when to branch into parallel computation and when to merge, serving as a middle ground between purely sequential autoregression and parallel diffusion.



**Answer status:** Fully answered



7. Shotgun Approach vs. Long CoT
**Question**




- **Speaker:** Audience member

- **Start:** [00:58:54](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3534s)

- **End:** [00:59:18](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3558s)

- **Question:** What is your insight on the shotgun approach which is a test time compute and generate multiple parallel answer at the same time? Should we do more deeper answer? Is it better or wider answer? The analogy is like letting the same student do three time the same exam one hour or 20 time 15 minutes.



**Answer**


**Response segment 1**




- **Speaker:** Beidi Chen (Presenter)

- **Start:** [00:59:22](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3562s)

- **End:** [01:01:17](https://www.youtube.com/watch?v=ZaaVh_I0cPg&t=3677s)

- **Addresses:** 7

- **Answer:** She explains that from a system perspective, parallel generation (the shotgun approach) is more scalable and faster. From a machine learning perspective, there are diminishing returns on long chain-of-thought, and the two approaches are orthogonal; best-of-n sampling is probabilistic, while long chain-of-thought is useful for reflection. She concludes there is no single best approach—it depends on the perspective.



**Answer status:** Fully answered