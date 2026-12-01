Questions and Answers During the Video
1. Questions on close-ended task evaluation
**Question**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [00:13:12](https://www.youtube.com/watch?v=TO0CqzqiArM&t=792s)

- **End:** [00:13:16](https://www.youtube.com/watch?v=TO0CqzqiArM&t=796s)

- **Question:** Are there any questions?



**Answer**


**Response segment 1**




- **Speaker:** Audience

- **Start:** [00:13:16](https://www.youtube.com/watch?v=TO0CqzqiArM&t=796s)

- **End:** [00:13:17](https://www.youtube.com/watch?v=TO0CqzqiArM&t=797s)

- **Addresses:** 1

- **Answer:** No.



**Answer status:** Fully answered



2. Inquiries on BLEU score pre-training
**Question**




- **Speaker:** Audience

- **Start:** [00:28:13](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1693s)

- **End:** [00:28:26](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1706s)

- **Question:** I am curious if you pre-train on BLEU, wouldn't it cause the same problems as if your pre-training task is BLEU, then wouldn't it learn the ability to model language semantically in the first place?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [00:28:26](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1706s)

- **End:** [00:29:10](https://www.youtube.com/watch?v=TO0CqzqiArM&t=1750s)

- **Addresses:** 2

- **Answer:** That's a good point. They do real pre-training of BERT first, then continual pre-training for predicting BLEU using unlabeled sequences. Since they lack human annotations, they treat it as an unsupervised learning objective and use multi-task learning with BLURT and BERTScore.



**Answer status:** Fully answered



3. Statistical validation of human annotations
**Question**




- **Speaker:** Audience

- **Start:** [00:37:39](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2259s)

- **End:** [00:37:50](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2270s)

- **Question:** How do you handle validating human annotations, like for determining statistical significance?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [00:37:50](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2270s)

- **End:** [00:38:08](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2288s)

- **Addresses:** 3

- **Answer:** There is no perfect answer. People usually look at statistical metrics like performing a t-test to ensure the p-value is below a certain threshold.



**Answer status:** Partially answered



4. Higher internal variance in models vs humans
**Question**




- **Speaker:** Audience

- **Start:** [00:48:59](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2939s)

- **End:** [00:49:05](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2945s)

- **Question:** Does it mean the internal variance is higher than a human?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [00:49:05](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2945s)

- **End:** [00:49:14](https://www.youtube.com/watch?v=TO0CqzqiArM&t=2954s)

- **Addresses:** 4

- **Answer:** The variance is lower in LLMs than in humans, which is a good sign for research as it makes things easier, though the bias remains high.



**Answer status:** Fully answered



5. Automatic evaluation for short-answer QA
**Question**




- **Speaker:** Audience

- **Start:** [00:59:16](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3556s)

- **End:** [00:59:32](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3572s)

- **Question:** Going back to previous evaluations, some were short-answer currently. How would you validate like a short-answer QA type of thing where it's like multiple choice makes sense but if it's like short-answer QA, how would you say something is correct as an automatic metric?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [00:59:32](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3572s)

- **End:** [01:00:11](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3611s)

- **Addresses:** 5

- **Answer:** I actually don't know for sure, but for datasets like HotPot QA and BioASQ, they look at F1 scores for true and false labels, and also use an exact match metric which is punitive for minor variations.



**Answer status:** Partially answered



6. Meaning of HELM, harness, and original implementations
**Question**




- **Speaker:** Audience

- **Start:** [01:06:37](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3997s)

- **End:** [01:06:39](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3999s)

- **Question:** What is HELM, harness, and original implementations?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [01:06:39](https://www.youtube.com/watch?v=TO0CqzqiArM&t=3999s)

- **End:** [01:07:05](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4025s)

- **Addresses:** 6

- **Answer:** Each implementation does something different, though now they have started matching each other. At the time mentioned, one of them did constraint decoding, but I am not entirely sure which one did what.



**Answer status:** Partially answered



7. Mitigating bias when manually checking GPT-4 evaluations
**Question**




- **Speaker:** Audience

- **Start:** [01:20:18](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4818s)

- **End:** [01:20:44](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4844s)

- **Question:** If we are dealing with a specialized domain and run reference-free evals using GPT-4, is it bad practice to check a subset, rank them ourselves, and insert our own bias into the process by looking at many data points?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [01:20:44](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4844s)

- **End:** [01:22:06](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4926s)

- **Addresses:** 7

- **Answer:** I am less concerned about the biases of a single person than the scaled-up biases of GPT-4, which creates a monoculture. It is better for everyone to incorporate their own biases than to rely solely on GPT-4's uniform bias.



**Answer status:** Fully answered



8. Avoiding academic confirmation bias in model evaluation
**Question**




- **Speaker:** Audience

- **Start:** [01:22:08](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4928s)

- **End:** [01:22:47](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4967s)

- **Question:** How does one avoid a situation where one evaluates a model with GPT-4, concludes it is great, but everyone else thinks it is terrible, and it is just an academic pressuring themselves into publishing something that doesn't actually work?



**Answer**


**Response segment 1**




- **Speaker:** Yann Dubois (Presenter)

- **Start:** [01:22:47](https://www.youtube.com/watch?v=TO0CqzqiArM&t=4967s)

- **End:** [01:24:12](https://www.youtube.com/watch?v=TO0CqzqiArM&t=5052s)

- **Addresses:** 8

- **Answer:** Standardized benchmarks are used because people know how they are wrong. A better solution than just a simple prompt is writing a very detailed rubric of exactly what constitutes a good answer, similar to how professors evaluate students, and having GPT-4 apply that specific rubric.



**Answer status:** Fully answered