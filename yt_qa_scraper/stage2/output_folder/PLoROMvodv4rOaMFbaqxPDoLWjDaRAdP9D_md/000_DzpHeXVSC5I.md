Questions and Answers During the Video
1. Final project mentor assignment
**Question**




- **Speaker:** Audience member

- **Start:** [00:10:37](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=637s)

- **End:** [00:10:40](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=640s)

- **Question:** For the final project how are mentors assigned?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:10:40](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=640s)

- **End:** [00:11:15](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=675s)

- **Addresses:** 1

- **Answer:** If students find their own mentor who is interested in the project, that person can be the mentor. Otherwise, a course TA will be assigned by the TA in charge of final projects, who balances assignments based on mentor expertise and distributing students equally.



**Answer status:** Fully answered



2. Context dependency of word meaning
**Question**




- **Speaker:** Audience member

- **Start:** [00:41:32](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2492s)

- **End:** [00:42:04](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2524s)

- **Question:** The word vector method doesn't seem to solve the problem where similar meanings depend on context (e.g., "good" vs. "proficient" might be similar in some contexts but not others); how does it handle this?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:42:04](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2524s)

- **End:** [00:43:24](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2604s)

- **Addresses:** 2

- **Answer:** The current method learns one vector per word string, which doesn't capture context-dependent nuances yet (that comes later in the course). However, even with one vector, they will end up close to words semantically evoked by their different senses (e.g., "star" being close to both "nebula" and "celebrity").



**Answer status:** Partially answered (acknowledged as a limitation for now, to be addressed later)



3. Visualization of high-dimensional embeddings
**Question**




- **Speaker:** Audience member

- **Start:** [00:43:25](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2605s)

- **End:** [00:43:26](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2606s)

- **Question:** How are you visualizing the embeddings in a lower dimensional space?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:43:26](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2606s)

- **End:** [00:43:47](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2627s)

- **Addresses:** 3

- **Answer:** The visualizations used a method called t-SNE, which is a non-linear dimensionality reduction technique that often works better for high-dimensional neural representations than PCA.



**Answer status:** Fully answered



4. Determining embedding dimensionality
**Question**




- **Speaker:** Audience member

- **Start:** [00:43:48](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2628s)

- **End:** [00:43:58](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2638s)

- **Question:** How do you know how many dimensions are appropriate but not too many?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:43:58](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2638s)

- **End:** [00:44:46](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2686s)

- **Addresses:** 4

- **Answer:** It depends on the amount of data available and is often determined empirically. 100 dimensions are a starting point for performance; 300 dimensions were standard for a long time, but with modern large-scale models, 1,000 to 2,000 dimensions have become common.



**Answer status:** Fully answered



5. Metrics for word closeness
**Question**




- **Speaker:** Audience member

- **Start:** [00:44:48](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2688s)

- **End:** [00:45:11](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2711s)

- **Question:** We seem to use distance as the single metric for closeness, but isn't the distance between vectors the same regardless of direction? How does that work?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:45:11](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2711s)

- **End:** [00:45:20](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2720s)

- **Addresses:** 5

- **Answer:** We don't only use distance; directions in the vector space also have semantic meanings, which I will show an example of soon.



**Answer status:** Fully answered



6. Vector entry bounds
**Question**




- **Speaker:** Audience member

- **Start:** [00:45:21](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2721s)

- **End:** [00:45:32](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2732s)

- **Question:** The entries seem to be between -1 and 1; is there a reason for that or do we have bounds on them?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:45:32](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2732s)

- **End:** [00:46:02](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2762s)

- **Addresses:** 6

- **Answer:** They don't have to be bounded, although sometimes people length-normalize vectors. We use regularization methods to keep the coefficients small, so they don't grow to be huge.



**Answer status:** Fully answered



7. Multiple embeddings for polysemous words
**Question**




- **Speaker:** Audience member

- **Start:** [00:46:03](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2763s)

- **End:** [00:46:21](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2781s)

- **Question:** Is there a single embedding for each word or do we have multiple embeddings for words like "bank"?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:46:21](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2781s)

- **End:** [00:47:04](https://www.youtube.com/watch?v=DzpHeXVSC5I&t=2824s)

- **Addresses:** 7

- **Answer:** Currently, each word string has a single embedding, which can be thought of as an average over all its senses. This leads to the vector ending up similar to words semantically related to both senses.



**Answer status:** Fully answered