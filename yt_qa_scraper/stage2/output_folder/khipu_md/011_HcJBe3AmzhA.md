Questions and Answers During the Video
1. Disambiguating Word Meaning
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:37:25](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2245s)

- **End:** [00:37:34](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2254s)

- **Question:** How can we disambiguate between two potential meanings that a word like "notebook" can represent?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:37:34](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2254s)

- **End:** [00:38:09](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2289s)

- **Addresses:** The mechanism for disambiguating word meanings.

- **Answer:** We resolve ambiguity by looking at the context in which the word appears. By identifying surrounding words (e.g., "online" when talking about a "notebook"), we can determine the specific intended meaning (e.g., a laptop vs. paper).



**Answer status:** Fully answered.



2. Alignment with Principal Components
**Question**




- **Speaker:** Audience member

- **Start:** [00:38:09](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2289s)

- **End:** [00:38:13](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2293s)

- **Question:** Why do word vectors align with the principal components?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:38:15](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2295s)

- **End:** [00:38:29](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=2309s)

- **Addresses:** The reason for alignment with principal components.

- **Answer:** There is no specific reason why this should happen, though it is an interesting phenomenon observed when generating these kinds of vectors.



**Answer status:** Fully answered.



3. Training Large Language Models
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:52:15](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3135s)

- **End:** [00:52:26](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3146s)

- **Question:** Are there any questions on how we can train these language models to extract the meaning of text, rather than just words?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [00:52:50](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3170s)

- **End:** [00:53:01](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3181s)

- **Addresses:** The length of the input for Transformers.

- **Answer:** The question concerns the maximum length of the input when training Transformers, specifically whether they are masked language models or auto-regressive models.



**Response segment 2**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:53:01](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3181s)

- **End:** [00:53:32](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3212s)

- **Addresses:** The length of the input for Transformers.

- **Answer:** It varies depending on the architecture. Large models might handle 10,000 to 30,000 tokens, while smaller models run on local hardware typically handle 512 to 1,000 tokens, which covers most paragraphs.



**Answer status:** Fully answered.



4. Understanding Clustering
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:37](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3217s)

- **End:** [00:53:50](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3230s)

- **Question:** In the clustering visualization, does each dot represent a word?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:53:50](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3230s)

- **End:** [00:53:53](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=3233s)

- **Addresses:** The identity of points in the clustering plot.

- **Answer:** Yes, the dots represent different instances or contexts of the word.



**Answer status:** Fully answered.



5. Statistical Validity of Patterns
**Question**




- **Speaker:** Martin (Audience member/Organizer)

- **Start:** [01:08:27](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4107s)

- **End:** [01:08:35](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4115s)

- **Question:** What does "valid" mean in the context of identifying spurious statistical patterns?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [01:08:35](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4115s)

- **End:** [01:11:21](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4281s)

- **Addresses:** The meaning of "validity" in statistical patterns.

- **Answer:** Validity in this context refers to the distinction between an intrinsic meaning that the model understands versus an extrinsic use of the words or text; current statistical models alone are insufficient to distinguish between them.



**Answer status:** Fully answered.



6. Multi-modal Context
**Question**




- **Speaker:** Audience member

- **Start:** [01:12:02](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4322s)

- **End:** [01:12:18](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4338s)

- **Question:** Regarding the multi-modal slide showing an image with a magician, what is the context in terms of images?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [01:12:24](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4344s)

- **End:** [01:12:43](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4363s)

- **Addresses:** The role of images as context.

- **Answer:** The example demonstrates one way to build such a system; Transformers and recurrent networks can process sequences of different modalities, including images.



**Answer status:** Fully answered.



7. NLP vs. Conversational Interfaces
**Question**




- **Speaker:** Audience member

- **Start:** [01:14:14](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4454s)

- **End:** [01:14:37](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4477s)

- **Question:** What is the principal difference between natural language processing and a standard conversational interface?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [01:14:37](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4477s)

- **End:** [01:15:26](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=4526s)

- **Addresses:** The difference between NLP and conversational AI.

- **Answer:** They are essentially the same thing because domains like NLP and computer vision were traditionally defined by the problems they solved rather than techniques, but modern techniques are now unified across these domains.



**Answer status:** Fully answered.



8. Safety and AI Technology
**Question**




- **Speaker:** Audience member

- **Start:** [03:08:44](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11324s)

- **End:** [03:09:25](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11365s)

- **Question:** What is the role of data scientists and computer scientists in guaranteeing the population is safe from hazards like deepfakes and fake news as these generative models get better?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Generative Models session)

- **Start:** [03:09:25](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11365s)

- **End:** [03:09:27](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11367s)

- **Addresses:** The responsibility of scientists regarding AI safety.

- **Answer:** This is a good question and an important consideration.



**Answer status:** No answer found (Response was a acknowledgement only).



9. Temporal Consistency in Finaki
**Question**




- **Speaker:** Audience member

- **Start:** [03:16:53](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11813s)

- **End:** [03:17:25](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11845s)

- **Question:** In an algorithm like Finaki, how do you assure temporal consistency, as objects appear flickery despite contextual consistency?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Generative Models session)

- **Start:** [03:17:25](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11845s)

- **End:** [03:18:55](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=11935s)

- **Addresses:** The mechanisms for maintaining temporal consistency.

- **Answer:** The flickering is likely due to video compression and discretization (like in GIFs). The team uses causal attention over time to ensure that representations do not change even when encoding different amounts of frames, though there is still a lot of work to be done.



**Answer status:** Fully answered.



10. Link Prediction Data Splitting
**Question**




- **Speaker:** Audience member

- **Start:** [09:04:02](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=32642s)

- **End:** [09:04:22](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=32662s)

- **Question:** Is there any care we should take when splitting data into training and test sets for graph problems to ensure they are independent but still make sense?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (GNN session)

- **Start:** [09:04:22](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=32662s)

- **End:** [09:05:14](https://www.youtube.com/watch?v=HcJBe3AmzhA&t=32714s)

- **Addresses:** Best practices for data splitting in graphs.

- **Answer:** In link prediction, you often hide whether edges exist or not for the training phase to create the test set. Because nodes are related in semi-supervised learning, the IID (Independent and Identically Distributed) assumption breaks, so you must rethink the split by setting aside specific links and using negative samples.



**Answer status:** Fully answered.