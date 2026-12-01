Questions and Answers During the Video
1. Why care about parsing?
**Question**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:00:32](https://www.youtube.com/watch?v=85jixvhCOQw&t=32s)

- **End:** [00:00:34](https://www.youtube.com/watch?v=85jixvhCOQw&t=34s)

- **Question:** Why do we care about parsing?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:03:08](https://www.youtube.com/watch?v=85jixvhCOQw&t=188s)

- **End:** [00:04:42](https://www.youtube.com/watch?v=85jixvhCOQw&t=282s)

- **Addresses:** Explains utility for sentiment analysis (better understanding of relation between words like "soup", "bad", "good") and machine translation (predicting trees instead of just strings improves performance).

- **Answer:** Parsing helps in tasks like sentiment analysis by showing structural relationships (e.g., relating "soup" and "bad" directly) and improves machine translation accuracy when models predict tree structures alongside word sequences.



**Answer status:** Fully answered



2. Why is parsing hard?
**Question**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:10:34](https://www.youtube.com/watch?v=85jixvhCOQw&t=634s)

- **End:** [00:10:36](https://www.youtube.com/watch?v=85jixvhCOQw&t=636s)

- **Question:** Why is parsing hard?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:10:36](https://www.youtube.com/watch?v=85jixvhCOQw&t=636s)

- **End:** [00:13:21](https://www.youtube.com/watch?v=85jixvhCOQw&t=801s)

- **Addresses:** Ambiguity in sentence structures.

- **Answer:** Parsing is difficult due to ambiguity in language, illustrated by examples like "Fat people eat candy" vs. "Fat people eat, accumulate" or the classic "Fruit flies like a banana" which can be interpreted in multiple ways depending on the underlying syntactic tree.



**Answer status:** Fully answered



3. How to recover the derivation?
**Question**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:17:58](https://www.youtube.com/watch?v=85jixvhCOQw&t=1078s)

- **End:** [00:18:12](https://www.youtube.com/watch?v=85jixvhCOQw&t=1092s)

- **Question:** Given a sentence, how can we recover the order of things that derived it or determine if it can even be derived from the grammar?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:18:14](https://www.youtube.com/watch?v=85jixvhCOQw&t=1094s)

- **End:** [00:18:32](https://www.youtube.com/watch?v=85jixvhCOQw&t=1112s)

- **Addresses:** Representing the derivation as a tree and using parsing algorithms.

- **Answer:** The derivation can be visualized as a tree structure (e.g., replacing S with NP and VP), and for a given context-free grammar, parsing algorithms are used to work backwards from the sentence to find the derivation tree.



**Answer status:** Fully answered



4. How to find the best derivation?
**Question**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:22:15](https://www.youtube.com/watch?v=85jixvhCOQw&t=1335s)

- **End:** [00:22:18](https://www.youtube.com/watch?v=85jixvhCOQw&t=1338s)

- **Question:** How do we find the best derivation?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:22:18](https://www.youtube.com/watch?v=85jixvhCOQw&t=1338s)

- **End:** [00:22:23](https://www.youtube.com/watch?v=85jixvhCOQw&t=1343s)

- **Addresses:** Using dynamic programming.

- **Answer:** The solution is to use dynamic programming to search through potential derivations efficiently.



**Answer status:** Fully answered



5. What are the 3 parsing problems?
**Question**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:37:11](https://www.youtube.com/watch?v=85jixvhCOQw&t=2231s)

- **End:** [00:37:13](https://www.youtube.com/watch?v=85jixvhCOQw&t=2233s)

- **Question:** What are the three parsing problems?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [00:37:13](https://www.youtube.com/watch?v=85jixvhCOQw&t=2233s)

- **End:** [00:38:09](https://www.youtube.com/watch?v=85jixvhCOQw&t=2289s)

- **Addresses:** Recognition, derivation, and disambiguation.

- **Answer:** The three problems are 1) recognition (is this sentence in the grammar?), 2) derivation (what is the derivation?), and 3) disambiguation (what is the best derivation?), which CKY can solve in polynomial time.



**Answer status:** Fully answered



6. How do I know which is the head and which is the modifier?
**Question**




- **Speaker:** Unknown speaker (Audience)

- **Start:** [02:06:01](https://www.youtube.com/watch?v=85jixvhCOQw&t=7561s)

- **End:** [02:06:05](https://www.youtube.com/watch?v=85jixvhCOQw&t=7565s)

- **Question:** How do I know which is the head and which is the modifier?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [02:06:06](https://www.youtube.com/watch?v=85jixvhCOQw&t=7566s)

- **End:** [02:06:33](https://www.youtube.com/watch?v=85jixvhCOQw&t=7593s)

- **Addresses:** Scoring arcs based on roles.

- **Answer:** The model assigns a score to each specific arc (a directed edge from head to modifier) based on features. The order matters; scoring an arc from A to B is different from scoring one from B to A because the features and learned weights are directional.



**Answer status:** Fully answered



7. When I choose which action to apply, how do I choose?
**Question**




- **Speaker:** Unknown speaker (Audience)

- **Start:** [02:21:43](https://www.youtube.com/watch?v=85jixvhCOQw&t=8503s)

- **End:** [02:22:04](https://www.youtube.com/watch?v=85jixvhCOQw&t=8524s)

- **Question:** When I choose which action to apply (shift/reduce), how do I choose the correct one?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [02:22:05](https://www.youtube.com/watch?v=85jixvhCOQw&t=8525s)

- **End:** [02:23:00](https://www.youtube.com/watch?v=85jixvhCOQw&t=8580s)

- **Addresses:** Defining an ordering/priority for actions.

- **Answer:** You can define a system-specific priority rule (e.g., always prefer shift before reduce, or vice versa) to guide the training. Since the model learns from an oracle sequence of gold actions, it learns to predict which action is better in a given configuration.



**Answer status:** Fully answered



8. How do you deal with multi-word expressions?
**Question**




- **Speaker:** Unknown speaker (Audience)

- **Start:** [02:44:13](https://www.youtube.com/watch?v=85jixvhCOQw&t=9853s)

- **End:** [02:44:23](https://www.youtube.com/watch?v=85jixvhCOQw&t=9863s)

- **Question:** How do you deal with multi-word expressions because the whole expression could be a head or a modifier?



**Answer**


**Response segment 1**




- **Speaker:** Yoav Goldberg (Presenter)

- **Start:** [02:44:26](https://www.youtube.com/watch?v=85jixvhCOQw&t=9866s)

- **End:** [02:45:25](https://www.youtube.com/watch?v=85jixvhCOQw&t=9925s)

- **Addresses:** Annotating sequences as a unit.

- **Answer:** You treat the sequence as one unit by adding a notation where everything in the expression depends on the first word with a special "MWE" (multi-word expression) label, then parse as usual.



**Answer status:** Fully answered