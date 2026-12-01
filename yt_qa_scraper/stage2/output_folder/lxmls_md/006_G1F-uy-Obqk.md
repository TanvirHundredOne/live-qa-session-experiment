Questions and Answers During the Video
1. Typical vocabulary size in language models
**Question**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:12:42](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=762s)

- **End:** [00:12:47](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=767s)

- **Question:** How big is the sequence length for typical language models today?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:12:48](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=768s)

- **End:** [00:13:06](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=786s)

- **Addresses:** Typical vocabulary size and training data volume.

- **Answer:** The speaker notes that the specific sequence length (N) for models like GPT is not publicly disclosed, but mentions that his own team used a training dataset of 2.5 trillion words.



**Answer status:** Partially answered



2. Why multiply probabilities?
**Question**




- **Speaker:** Audience member

- **Start:** [00:51:36](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=3096s)

- **End:** [00:52:00](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=3120s)

- **Question:** How would you calculate the probability of a sequence of words for an n-gram model, and why multiply the probabilities?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:52:01](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=3121s)

- **End:** [00:53:07](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=3187s)

- **Addresses:** Calculation of n-gram model probability and the multiplication process.

- **Answer:** The presenter explains that for each word in the sequence, you look up the probability of that word given its preceding history (the n-1 words) and multiply all these conditional probabilities together.



**Answer status:** Fully answered



3. Data selection and curation strategies
**Question**




- **Speaker:** Audience member

- **Start:** [01:22:36](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4956s)

- **End:** [01:22:56](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4976s)

- **Question:** How do you select and create the training data for language models?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [01:25:25](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=5125s)

- **End:** [01:27:31](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=5251s)

- **Addresses:** Data selection, curation, and the challenges of bias.

- **Answer:** The speaker explains that there are no standard objective rules for data selection; he advises researchers to be transparent and reproducible in their decisions. He highlights that filtering for "quality" often introduces biases and that there is no perfectly unbiased sample at the scale of modern training data.



**Answer status:** Fully answered



4. Perplexity vs. Entropy vs. Cross-Entropy
**Question**




- **Speaker:** Audience member

- **Start:** [02:45:53](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=9953s)

- **End:** [02:46:07](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=9967s)

- **Question:** What is the difference between perplexity, entropy, and cross-entropy?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [02:46:08](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=9968s)

- **End:** [02:46:13](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=9973s)

- **Addresses:** Difference between perplexity, entropy, and cross-entropy.

- **Answer:** The speaker acknowledges he skipped this part of the lecture because he assumed cross-entropy might not be a familiar concept to all, then begins to explain the relationship.



**Answer status:** Partially answered



5. Mitigating data quality dilemmas
**Question**




- **Speaker:** Audience member

- **Start:** [02:54:18](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10458s)

- **End:** [02:54:50](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10490s)

- **Question:** What is your opinion on the best way to mitigate the dilemma of ensuring high-quality data when manual human checking is impossible?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [02:54:53](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10493s)

- **End:** [02:57:33](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10653s)

- **Addresses:** Data quality mitigation strategies.

- **Answer:** The speaker suggests that deduplication is a practical and effective step. He also emphasizes developing better processes for exploring and understanding data (such as using information retrieval or topic models) and researching methods to attribute model outputs back to specific parts of the pre-training data.



**Answer status:** Fully answered



6. Contrived evaluation using synthesized data
**Question**




- **Speaker:** Audience member

- **Start:** [02:57:53](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10673s)

- **End:** [02:58:46](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10726s)

- **Question:** Could we use synthesized or encrypted data to create more controllable evaluation sets where we know definitively if the output is correct?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [02:58:47](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10727s)

- **End:** [02:59:03](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=10743s)

- **Addresses:** The proposal for synthesized data evaluation.

- **Answer:** The speaker confirms that the student is proposing to contrive evaluation metrics using synthesized data, acknowledging this as an interesting research approach.



**Answer status:** Fully answered