Questions and Answers During the Video
1. Capturing Relationships with Word Vectors
**Question**




- **Speaker:** Audience member

- **Start:** [21:26](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1286s)

- **End:** [21:36](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1296s)

- **Question:** If you subtract the distance between two words (e.g., man and king), does that capture a concept of the relationship between them, such as a "ruler" concept?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [21:43](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1303s)

- **End:** [22:27](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1347s)

- **Addresses:** 1

- **Answer:** Yes, taking the difference between two vectors does capture some relationship. The difference vector between "man" and "king" reflects a "ruler" concept, which is the same vector used when adding it to "woman" to arrive at "queen." You have a difference vector that can encode both gender and relational concepts depending on the words involved.



**Answer status:** Fully answered.



2. Handling Multiple Word Vectors
**Question**




- **Speaker:** Audience member

- **Start:** [22:32](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1352s)

- **End:** [22:45](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1365s)

- **Question:** In Word2vec, you get two vectors for each word (a u and a v), but later you only have one. How do you go from two to one?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [22:46](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1366s)

- **End:** [23:24](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1404s)

- **Addresses:** 2

- **Answer:** The common practice is to just average the two vectors. They end up being very close to each other because you are iterating through every position in the text. Even though they vary during the neural network training, in the end, they are effectively the same.



**Answer status:** Fully answered.



3. Limits of Analogies
**Question**




- **Speaker:** Audience member

- **Start:** [23:28](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1408s)

- **End:** [23:40](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1420s)

- **Question:** Can you chain this process by using the answer of one analogy to then be placed into the analogy function of another, and see how far away you can go before it starts to break down?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [23:42](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1422s)

- **End:** [24:26](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1466s)

- **Addresses:** 3

- **Answer:** Yes, you can do that to see how distant of a relationship between two words you can calculate. It does not always work, and there are examples where it fails, but it is something you can experiment with at home to see how it performs.



**Answer status:** Fully answered.



4. Separating Word Vector Sets
**Question**




- **Speaker:** Audience member

- **Start:** [24:29](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1469s)

- **End:** [24:37](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1477s)

- **Question:** Why do we use two separate sets of vectors for Word2vec; is it to get more parameters or is there another reason?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [25:38](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1538s)

- **End:** [26:48](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1608s)

- **Addresses:** 4

- **Answer:** Using two separate sets makes the math easier. If you use the same vectors for the center and outside words, you would eventually hit the same word during the normalization step, resulting in a quadratic term (an x squared term), which makes the math much messier. By keeping them disjoint, the math remains simpler.



**Answer status:** Fully answered.



5. Frequency Weighting for Negative Sampling
**Question**




- **Speaker:** Professor Christopher Manning

- **Start:** [32:34](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1954s)

- **End:** [32:44](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1964s)

- **Question:** If I take probabilities and raise them to the power of 3/4, what does that end up doing?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [32:45](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1965s)

- **End:** [33:14](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1994s)

- **Addresses:** 5

- **Answer:** Some less frequent words become sampled more.



**Response segment 2**




- **Speaker:** Professor Christopher Manning

- **Start:** [33:15](https://www.youtube.com/watch?v=nBor4jfWetQ&t=1995s)

- **End:** [33:31](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2011s)

- **Addresses:** 5

- **Answer:** Yes, you are moving in the direction of uniform sampling, which has been found to improve results. You increase the probability of less frequent words compared to their original relative frequencies, though you do not go all the way to purely uniform sampling.



**Answer status:** Fully answered.



6. Co-occurrence Matrix Dimensions
**Question**




- **Speaker:** Audience member

- **Start:** [45:26](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2726s)

- **End:** [45:34](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2734s)

- **Question:** The original co-occurrence matrix you showed was not square; shouldn't it be square?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [45:36](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2736s)

- **End:** [45:57](https://www.youtube.com/watch?v=nBor4jfWetQ&t=2757s)

- **Addresses:** 6

- **Answer:** If you are doing vocabulary to vocabulary, yes, it should be square. There is another way you can do it, which is words versus documents, where it would not be square, but you are right that for the former case it should be.



**Answer status:** Fully answered.