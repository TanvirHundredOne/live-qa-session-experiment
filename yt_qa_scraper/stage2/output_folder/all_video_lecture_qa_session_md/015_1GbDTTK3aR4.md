Questions and Answers During the Video
1. What does the Dartmouth conference stand for?
**Question**




- **Speaker:** Ashish Vaswani

- **Start:** [00:00:06](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=6s)

- **End:** [00:00:28](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=28s)

- **Question:** What does the Dartmouth conference represent and who started it?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [00:00:32](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=32s)

- **End:** [00:00:41](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=41s)

- **Addresses:** Who started it.

- **Answer:** Ashish suggests John McCarthy started the project/conference.



**Answer status:** Partially answered



2. What was the motivation for Post-layer norm?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:24:45](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1485s)

- **End:** [00:24:48](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1488s)

- **Question:** What was the reasoning behind the post-layer norm formulation?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [00:24:48](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1488s)

- **End:** [00:25:25](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1525s)

- **Addresses:** Reasoning for pre vs. post-layer norm.

- **Answer:** Ashish explains that post-layer norm squashes both the residual and additive parts, while pre-layer norm leaves the activations from lower layers untouched along the residual path.



**Answer status:** Fully answered



3. Do you agree with the research on induction heads?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:30:57](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1857s)

- **End:** [00:31:04](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1864s)

- **Question:** Do you believe the research suggesting induction heads are causing in-context learning?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [00:31:06](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1866s)

- **End:** [00:32:18](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=1938s)

- **Addresses:** Validity of induction heads as the cause of in-context learning.

- **Answer:** Ashish expresses uncertainty, noting he hasn't followed the most recent research on superposition and induction heads closely enough to confirm if they are the primary driver of in-context learning.



**Answer status:** Fully answered



4. Clarification on sparsity and convolutions
**Question**




- **Speaker:** Audience Member

- **Start:** [00:43:56](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2636s)

- **End:** [00:44:09](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2649s)

- **Question:** How is this sparse attention scheme different from just using convolutions, given you lose long-distance context?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [00:44:10](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2650s)

- **End:** [00:44:53](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=2693s)

- **Addresses:** Difference between sparse attention and convolutions.

- **Answer:** Ashish notes the similarity, explaining that sparse attention attempts to dynamically guess which tokens will attend to each other based on content rather than being a static local window like a convolution.



**Answer status:** Fully answered



5. Why did non-autoregressive decoding fail?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:05:07](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3907s)

- **End:** [01:05:17](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3917s)

- **Question:** Can you explain why the original approach of decoding in parallel and iteratively refining didn't work?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [01:05:19](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=3919s)

- **End:** [01:07:27](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4047s)

- **Addresses:** Reasons for failure of non-autoregressive decoding.

- **Answer:** Learning the ordering of generation is difficult; the model needs an "oracle" or a way to determine conditional independence between tokens in parallel without having learned an explicit sequence.



**Answer status:** Fully answered



6. Do you agree with Yann LeCun on world models?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:07:31](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4051s)

- **End:** [01:08:01](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4081s)

- **Question:** Yann LeCun thinks scaling doesn't help models understand the real world. Do you agree?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [01:08:06](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4086s)

- **End:** [01:09:02](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4142s)

- **Addresses:** Agreement with LeCun on scaling and world models.

- **Answer:** Ashish highlights that while they might not be pure world models, current large language models are being used effectively in robotics as planners, suggesting they carry more world information than expected.



**Answer status:** Fully answered



7. What are the fundamental problems in multi-agent systems?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:13:04](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4384s)

- **End:** [01:13:20](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4400s)

- **Question:** What are the fundamental issues in making a bunch of agents work together?



**Answer**


**Response segment 1**




- **Speaker:** Ashish Vaswani

- **Start:** [01:13:21](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4401s)

- **End:** [01:13:42](https://www.youtube.com/watch?v=1GbDTTK3aR4&t=4422s)

- **Addresses:** Challenges in multi-agent systems.

- **Answer:** Ashish identifies three core problems: goal decomposition, coordination, and verification.



**Answer status:** Fully answered