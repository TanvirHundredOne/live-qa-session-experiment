Questions and Answers During the Video
1. Calculating gradients in backpropagation
**Question**




- **Speaker:** Audience member

- **Start:** [00:11:21](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=681s)

- **End:** [00:11:34](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=694s)

- **Question:** Why are we taking partial J over partial... should we take partial J (with respect to other parameters)?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:11:35](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=695s)

- **End:** [00:12:05](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=725s)

- **Addresses:** The necessity of backpropagating through the hidden states to update weight matrices.

- **Answer:** The professor confirms they are doing that as well, but explains that one must walk the partials along the computational graph backwards, passing through the weight matrices at each step to arrive at previous hidden states.



**Answer status:** Fully answered



2. Does removing nonlinearity prevent gradient issues?
**Question**




- **Speaker:** Audience member

- **Start:** [00:21:25](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1285s)

- **End:** [00:21:42](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1302s)

- **Question:** In one of the earlier slides, you mentioned the exponentiation happened during their analysis; they removed the nonlinearity. Does sort of exponentiation prevent vanishing or exploding gradients?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:21:43](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1303s)

- **End:** [00:22:48](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=1368s)

- **Addresses:** Whether removing nonlinearity solves the vanishing/exploding gradient problem.

- **Answer:** The professor clarifies it does not solve the problem. While using a flattening function like tanh might help slightly with stability, it does not prevent the gradient from vanishing or exploding when repeatedly multiplying matrices across long sequences.



**Answer status:** Fully answered



3. Determining the threshold for gating
**Question**




- **Speaker:** Audience member

- **Start:** [00:39:00](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2340s)

- **End:** [00:39:04](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2344s)

- **Question:** How are we deciding the threshold?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:39:05](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2345s)

- **End:** [00:40:22](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2422s)

- **Addresses:** How the model decides what to forget or remember via gating.

- **Answer:** The model does not use a hard threshold. Instead, it learns a full vector of probabilities (via gates) through training, allowing it to decide which specific dimensions of the cell state to retain or forget based on the input context.



**Answer status:** Fully answered



4. Does the LSTM addition operator affect exploding gradients?
**Question**




- **Speaker:** Audience member

- **Start:** [00:44:01](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2641s)

- **End:** [00:44:12](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2652s)

- **Question:** Since you're mentioning that those plus (additive connections) help vanishing gradients, does it help with exploding gradients at all? Does it make it worse, or is there no difference?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:44:13](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2653s)

- **End:** [00:44:26](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=2666s)

- **Addresses:** The effect of additive connections on exploding gradients.

- **Answer:** Yes, it also helps with exploding gradients because the architecture avoids the repeated sequence of matrix multiplications, utilizing an addition operator instead.



**Answer status:** Fully answered



5. Encoder-decoder vs. deeper neural network
**Question**




- **Speaker:** Audience member

- **Start:** [01:10:10](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4210s)

- **End:** [01:10:18](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4218s)

- **Question:** What is the difference between this encoder-decoder model and just using a deeper neural network with more layers?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [01:10:23](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4223s)

- **End:** [01:11:21](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4281s)

- **Addresses:** Why encoder-decoder architectures are preferred over simple deep networks for translation.

- **Answer:** Translation requires managing word order changes and differences in sentence structure/length (e.g., adding or removing function words). Simply building layers on top of the source sentence is historically unsuccessful at handling these structural discrepancies compared to encoding a source representation and generating an output.



**Answer status:** Fully answered



6. Bidirectionality in the encoder
**Question**




- **Speaker:** Audience member

- **Start:** [01:11:22](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4282s)

- **End:** [01:11:26](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4286s)

- **Question:** Is that (encoder) bidirectional or just like the encoder?



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [01:11:27](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4287s)

- **End:** [01:11:55](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw&t=4315s)

- **Addresses:** Whether the encoder in the described model is bidirectional.

- **Answer:** While the encoder could be bidirectional and that might perform better, the original, famous Google implementation used at the time did not use a bidirectional encoder; it simply took the final hidden state.



**Answer status:** Fully answered