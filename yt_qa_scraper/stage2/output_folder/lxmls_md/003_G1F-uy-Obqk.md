Questions and Answers During the Video
1. What does it mean when you can predict the next word?
**Question**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:03:20](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=200s)

- **End:** [00:03:23](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=203s)

- **Question:** What does it mean when you can do that [predict the next word]?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:03:23](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=203s)

- **End:** [00:03:52](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=232s)

- **Addresses:** 1

- **Answer:** It means being able to facilitate conversations (like chat systems), transcribe speech, perform translations, or digitize text via optical character recognition.



**Answer status:** Fully answered



2. Anyone want to venture how big is N [the training sequence length]?
**Question**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:12:44](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=764s)

- **End:** [00:12:48](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=768s)

- **Question:** Anyone want to venture how big is N [the training sequence length] today to build [a model]?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [00:12:49](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=769s)

- **End:** [00:13:08](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=788s)

- **Addresses:** 2

- **Answer:** The exact size of N for models like GPT is not publicly disclosed, but his team once built a model using 2.5 trillion words for training.



**Answer status:** Fully answered



3. Why do we multiply the probabilities?
**Question**




- **Speaker:** Audience member

- **Start:** [01:22:21](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4941s)

- **End:** [01:22:25](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4945s)

- **Question:** Why do we multiply the probabilities [together]?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [01:22:38](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4958s)

- **End:** [01:22:58](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4978s)

- **Addresses:** 3

- **Answer:** The speaker defers to a previous explanation where the chain rule is applied to compute the probability of a sequence by conditioning each word on its history, resulting in a product of individual conditional probabilities.



**Answer status:** Fully answered



4. How do you select and create the data?
**Question**




- **Speaker:** Audience member

- **Start:** [01:22:49](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4969s)

- **End:** [01:22:52](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=4972s)

- **Question:** How do you select and create the data?



**Answer**


**Response segment 1**




- **Speaker:** Noah Smith (Presenter)

- **Start:** [01:25:28](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=5128s)

- **End:** [01:27:31](https://www.youtube.com/watch?v=G1F-uy-Obqk&t=5251s)

- **Addresses:** 4

- **Answer:** Selection is largely experimental and observations-based rather than theory-driven. It is crucial to be transparent and reproducible about decisions. Curation involves handling issues like quality filtering, which can introduce biases (e.g., standard vs. minority dialects, or formal vs. informal language). There is no unbiased data sample, especially at the scale used today.



**Answer status:** Fully answered