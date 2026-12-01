Questions and Answers During the Video
1. Goal of generative models
**Question**




- **Speaker:** Presenter

- **Start:** [00:00:57](https://www.youtube.com/watch?v=12vapcmhLD4&t=57s)

- **End:** [00:01:06](https://www.youtube.com/watch?v=12vapcmhLD4&t=66s)

- **Question:** Can we learn something, some black box, which can generate data which is similar to those real data points?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:01:06](https://www.youtube.com/watch?v=12vapcmhLD4&t=66s)

- **End:** [00:01:14](https://www.youtube.com/watch?v=12vapcmhLD4&t=74s)

- **Addresses:** The feasibility of generating data that resembles real data.

- **Answer:** Yes, this is the core objective of generative models, which aim to produce fake data that looks like real data.



**Answer status:** Fully answered



2. Meaning of "half" in generative density modeling
**Question**




- **Speaker:** Audience member

- **Start:** [00:14:42](https://www.youtube.com/watch?v=12vapcmhLD4&t=882s)

- **End:** [00:14:44](https://www.youtube.com/watch?v=12vapcmhLD4&t=884s)

- **Question:** What does you mean by "half"?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:14:46](https://www.youtube.com/watch?v=12vapcmhLD4&t=886s)

- **End:** [00:15:32](https://www.youtube.com/watch?v=12vapcmhLD4&t=932s)

- **Addresses:** Clarification on the term "half" (in the context of having/knowing a probability distribution).

- **Answer:** "Half" refers to having a closed-form mathematical formula for the probability distribution 𝑝(𝑥) that nature provides or that the generator model creates. The presenter clarifies that while this is theoretically possible, it is a very strong and unrealistic assumption for most real-world applications.



**Answer status:** Fully answered



3. Optimizing the discriminator for fixed x
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:53](https://www.youtube.com/watch?v=12vapcmhLD4&t=3953s)

- **End:** [01:05:56](https://www.youtube.com/watch?v=12vapcmhLD4&t=3956s)

- **Question:** Are they [A and B, the terms in the loss function] not constant?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:05:56](https://www.youtube.com/watch?v=12vapcmhLD4&t=3956s)

- **End:** [01:06:29](https://www.youtube.com/watch?v=12vapcmhLD4&t=3989s)

- **Addresses:** Clarification on whether the terms in the loss function are constants.

- **Answer:** The presenter acknowledges they are not constant and depend on 𝑥, but explains that for the purpose of derivation, they are assuming 𝑥 is fixed for a moment to determine the best discriminator response 𝑑(𝑥) for that specific input.



**Answer status:** Fully answered



4. Maximizing the integral vs. maximizing the integrand
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:57](https://www.youtube.com/watch?v=12vapcmhLD4&t=4017s)

- **End:** [01:07:12](https://www.youtube.com/watch?v=12vapcmhLD4&t=4032s)

- **Question:** You are only maximizing what is inside the integral for a given x, not the whole integral?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:07:12](https://www.youtube.com/watch?v=12vapcmhLD4&t=4032s)

- **End:** [01:08:22](https://www.youtube.com/watch?v=12vapcmhLD4&t=4102s)

- **Addresses:** Clarification on the optimization strategy for the integral.

- **Answer:** The presenter confirms that they are maximizing the expression inside the integral for every given 𝑥. He explains that because this holds for any possible 𝑥 (sampled according to the distribution), maximizing the integrand at every point effectively maximizes the total expectation (the integral itself).



**Answer status:** Fully answered



5. Implementation of generator update
**Question**




- **Speaker:** Audience member

- **Start:** [01:29:39](https://www.youtube.com/watch?v=12vapcmhLD4&t=5379s)

- **End:** [01:29:45](https://www.youtube.com/watch?v=12vapcmhLD4&t=5385s)

- **Question:** You are saying in practice you first use the generator?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:29:45](https://www.youtube.com/watch?v=12vapcmhLD4&t=5385s)

- **End:** [01:30:10](https://www.youtube.com/watch?v=12vapcmhLD4&t=5410s)

- **Addresses:** Sequence of operations in the training algorithm.

- **Answer:** The presenter confirms that the generator is used to produce the fake data sample 𝐺(𝑧), which is then used alongside real data to update the discriminator. He clarifies that since the training steps alternate, the exact order of which network is updated first does not fundamentally change the iterative process.



**Answer status:** Fully answered