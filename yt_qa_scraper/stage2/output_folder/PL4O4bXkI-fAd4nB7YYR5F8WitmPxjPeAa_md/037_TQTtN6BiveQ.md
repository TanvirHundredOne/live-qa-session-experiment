Questions and Answers During the Video
1. Determining feature representation size
**Question**




- **Speaker:** Presenter

- **Start:** [00:01:42](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=102s)

- **End:** [00:01:46](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=106s)

- **Question:** How many features (𝑘) are needed to get a reasonable word representation?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:01:48](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=108s)

- **End:** [00:02:16](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=136s)

- **Addresses:** The presenter discusses "one-hot encoding" as the easiest way to translate a word into a feature vector.

- **Answer:** The presenter notes that one-hot encoding, where a vector has a '1' at the word's position and '0' everywhere else, is the simplest method, though it is problematic because it does not capture semantic relationships between words.



**Answer status:** Partially answered (The presenter explains one-hot encoding but doesn't define an optimal 𝑘, moving instead to discuss the limitations of the method).



2. Parallelizing matrix computation
**Question**




- **Speaker:** Presenter

- **Start:** [00:10:45](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=645s)

- **End:** [00:10:47](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=647s)

- **Question:** How would you parallelize computing the co-occurrence matrix?



**Answer**


**Response segment 1**




- **Speaker:** Audience member / Presenter

- **Start:** [00:10:57](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=657s)

- **End:** [00:11:15](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=675s)

- **Addresses:** The audience member suggests splitting the data and adding results together.

- **Answer:** The audience member explains that you can split the data (e.g., different language Wikipedias), compute the matrix for each part, and sum them together.



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [00:11:16](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=676s)

- **End:** [00:11:29](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=689s)

- **Addresses:** The presenter identifies the computing paradigm.

- **Answer:** The presenter confirms this approach is called MapReduce, which allows for computing a large co-occurrence matrix across a huge corpus.



**Answer status:** Fully answered.



3. Symmetry of the co-occurrence matrix
**Question**




- **Speaker:** Presenter

- **Start:** [00:11:35](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=695s)

- **End:** [00:11:37](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=697s)

- **Question:** Should the co-occurrence matrix be symmetric?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:11:39](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=699s)

- **End:** [00:12:13](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=733s)

- **Addresses:** The nature of rows vs. columns and context vocabularies.

- **Answer:** Yes, it is usually symmetric. However, one could technically use a different vocabulary for context words, resulting in different row and column counts, though in reality, the vocabulary is typically the same and the matrix remains symmetric.



**Answer status:** Fully answered.



4. Selecting negative samples
**Question**




- **Speaker:** Presenter

- **Start:** [00:51:54](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3114s)

- **End:** [00:52:00](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3120s)

- **Question:** What could you use for the 'no' (negative) examples in the binary classifier approach?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:52:49](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3169s)

- **End:** [00:53:05](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3185s)

- **Addresses:** Defining negative samples for training.

- **Answer:** You use 'fake' pairs that do not appear together in the text. You can keep the same word 'd' but pair it with a random word 'n' that does not actually appear next to it.



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [00:53:45](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3225s)

- **End:** [00:54:11](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3251s)

- **Addresses:** Explaining how to sample negative examples.

- **Answer:** It is very simple: just sample a random word. Since the chance of a random word being the one that actually co-occurs is very small, this works well for negative sampling.



**Answer status:** Fully answered.



5. Handling distinct embedding matrices
**Question**




- **Speaker:** Audience member

- **Start:** [00:57:12](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3432s)

- **End:** [00:57:21](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3441s)

- **Question:** Every word has a word embedding, but can the same word have a different context embedding?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:57:22](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3442s)

- **End:** [00:57:39](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3459s)

- **Addresses:** Addressing the dual-embedding setup.

- **Answer:** Yes, it is true, and it is similar to the setup in GloVe. You could make them the same, but in Word2Vec, they typically use different ones.



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [00:57:40](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3460s)

- **End:** [00:58:05](https://www.youtube.com/watch?v=TQTtN6BiveQ&t=3485s)

- **Addresses:** Usefulness of context embeddings.

- **Answer:** You throw the context embeddings away after training anyway. We don't care about them; they are just there to facilitate the training of the main word embeddings.



**Answer status:** Fully answered.