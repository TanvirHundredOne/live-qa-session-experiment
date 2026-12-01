Questions and Answers During the Video
1. Why is the green vector pointed there?
**Question**




- **Speaker:** Audience member

- **Start:** [00:18:17](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1097s)

- **End:** [00:18:24](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1104s)

- **Question:** "Wait, wait, say again, why is it green point the green..."



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:18:24](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1104s)

- **End:** [00:18:57](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1137s)

- **Addresses:** Explaining the role of the green vector (decoder hidden state) in attention score calculation.

- **Answer:** The green vector is the hidden state of the decoder, which is used together with the encoder's hidden state vectors to calculate the attention scores. Specifically, the attention score at a position is a function of the encoder's hidden state at that position and the current hidden state of the decoder.



**Answer status:** Fully answered



2. Why don't you go all in with a neural network for input and output?
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:42](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1722s)

- **End:** [00:28:50](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1730s)

- **Question:** "Why don't go all in with even build like a neural network that's gna [input/output]?"



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:28:50](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1730s)

- **End:** [00:28:57](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=1737s)

- **Addresses:** Whether a neural network should be used to compute attention scores.

- **Answer:** Professor Manning acknowledges the suggestion and notes that he will get to that architecture on the next slide.



**Answer status:** Fully answered



3. Did you also try nonlinearity in the attention mechanism?
**Question**




- **Speaker:** Audience member

- **Start:** [00:34:46](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2086s)

- **End:** [00:34:49](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2089s)

- **Question:** "Yes, in the... you also try... nonlinearity?"



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:34:49](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2089s)

- **End:** [00:35:07](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2107s)

- **Addresses:** Whether nonlinearities were tested in the bilinear/multiplicative attention setup.

- **Answer:** No, they did not try adding non-linearity, as it did not seem especially necessary for their implementation.



**Answer status:** Fully answered



4. For the RNN attention, is there a need for positional information?
**Question**




- **Speaker:** Audience member

- **Start:** [00:35:17](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2117s)

- **End:** [00:35:30](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2130s)

- **Question:** "For the RNN attention stuff, is there a need for positional information or is that not required to solve the [problem]?"



**Answer**


**Response segment 1**




- **Speaker:** Professor Christopher Manning

- **Start:** [00:35:34](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2134s)

- **End:** [00:37:02](https://www.youtube.com/watch?v=J7ruSOIzhrE&t=2222s)

- **Addresses:** The necessity of positional embeddings in RNN-based attention models.

- **Answer:** It was not required for RNN-based attention. Because the RNN calculates hidden states sequentially, the encoder states inherently contain information about the past and the word's position in the sequence, making extra positional information unnecessary (unlike in Transformers).



**Answer status:** Fully answered