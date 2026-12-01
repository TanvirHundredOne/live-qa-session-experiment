Questions and Answers During the Video
1. Random parameter initialization
**Question**




- **Speaker:** Jake Williams

- **Start:** [00:10:46](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=646s)

- **End:** [00:10:56](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=656s)

- **Question:** What is a good initialization? What is a good set of word embeddings to use?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [00:13:02](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=782s)

- **End:** [00:13:48](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=828s)

- **Addresses:** 1

- **Answer:** The presenter proposes the "discernability hypothesis," which suggests that low-dimensional vectors should be able to discern features. He suggests assigning clearer vectors with more dimensional independencies to the most frequently appearing features to improve model distinguishability.



**Answer status:** Fully answered



2. Lottery ticket hypothesis application
**Question**




- **Speaker:** Jake Williams

- **Start:** [00:10:56](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=656s)

- **End:** [00:11:11](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=671s)

- **Question:** How can lottery ticket hypothesis interactive effects of randomly initialized embedding layers be avoided when constructing language models?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [00:13:02](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=782s)

- **End:** [00:13:48](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=828s)

- **Addresses:** 2

- **Answer:** By using the "bit Cipher" algorithm, which assigns vectors of zeros and ones deterministically to tokens, effectively generalizing one-hot vectors and allowing the model to work from a sparse, controlled feature set without relying on random initialization.



**Answer status:** Fully answered



3. Alternative self-attention approach
**Question**




- **Speaker:** Audience member

- **Start:** [00:24:30](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1470s)

- **End:** [00:24:40](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1480s)

- **Question:** Are we talking about an alternative approach to self-attention?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [00:24:41](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1481s)

- **End:** [00:28:16](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=1696s)

- **Addresses:** 3

- **Answer:** Yes, the presenter explains that in this modified version of self-attention, the focus is on treating the process as a feed-forward layer to produce feature weights based on existing vector similarities, rather than using standard transformation matrices for keys and queries to dimensionalize input vectors.



**Answer status:** Fully answered



4. Cold vs. warm start evaluation
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:52](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4072s)

- **End:** [01:08:04](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4084s)

- **Question:** In the plots that you showed for warm start versus cold start, does the cold start use the modified self-attention or the standard self-attention?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:08:07](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4087s)

- **End:** [01:09:37](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4177s)

- **Addresses:** 4

- **Answer:** Neither; the cold start plots were based on a strictly feed-forward experiment without self-attention. The comparison evaluated the efficacy of warm-starting a single-layer model using concatenated one-hot vectors versus cold-starting the same architecture.



**Answer status:** Fully answered



5. Microprocessor-based controllers
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:44](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4184s)

- **End:** [01:09:49](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4189s)

- **Question:** You're doing this with like hardware-based controllers, right?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:11:11](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4271s)

- **End:** [01:12:08](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4328s)

- **Addresses:** 5

- **Answer:** The presenter confirms the goal is to localize untrained PLMs (Precision Language Models) on microprocessors, like the Le Potato board, to function as hardware-based controllers that can learn from user interaction.



**Answer status:** Fully answered



6. Speech detection system integration
**Question**




- **Speaker:** Audience member

- **Start:** [01:12:15](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4335s)

- **End:** [01:12:25](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4345s)

- **Question:** On one of the slides we had the dialogue between the user and the [lamp], I'm wondering does that imply there is a speech-to-text system inside the mic?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:12:28](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4348s)

- **End:** [01:13:20](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4400s)

- **Addresses:** 6

- **Answer:** Yes, there is a process that accepts audio and uses a pre-trained 'wave2vec' system to transcribe phonetics into text, which then serves as input for the language model. The model works only from this transcribed text.



**Answer status:** Fully answered



7. Warm start strategy applicability
**Question**




- **Speaker:** Audience member

- **Start:** [01:13:33](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4413s)

- **End:** [01:13:54](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4434s)

- **Question:** You said that the feed-forward warm start is independent of the choice of self-attention; does that mean that the warm start strategy can be used for any network that uses a feed-forward layer, not just PLMs, but any LLM or any other network?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:13:55](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4435s)

- **End:** [01:15:25](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4525s)

- **Addresses:** 7

- **Answer:** The presenter explains that it can be applied to any prediction scenario featuring non-negative inputs and a softmax activation function. He notes there are complexities regarding middle-layer targets, but it is fundamentally applicable beyond linguistic data.



**Answer status:** Fully answered



8. Non-negative values requirement
**Question**




- **Speaker:** Audience member

- **Start:** [01:15:28](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4528s)

- **End:** [01:15:35](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4535s)

- **Question:** Could you point out which part of the process requires the values to be non-negative?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:15:37](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4537s)

- **End:** [01:16:16](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4576s)

- **Addresses:** 8

- **Answer:** The requirement arises from the use of logarithms in the softmax activation derivation; inputting negative values would disrupt the probability calculations.



**Answer status:** Fully answered



9. Performance difference: Naive vs. Optimized assignment
**Question**




- **Speaker:** Moderator

- **Start:** [01:16:25](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4585s)

- **End:** [01:16:33](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4593s)

- **Question:** What's the difference in performance between naive assignment and optimized or omniscient assignment for packing tokens into bit vectors and any experimental results?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:16:53](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4613s)

- **End:** [01:18:59](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4739s)

- **Addresses:** 9

- **Answer:** The presenter argues that document packing is an efficiency trick rather than a correct model of context, and that directly comparing naive versus optimized packing would require testing on "insanely big models." He explains that his team's method of dynamic batching is a more robust, non-quadratic alternative.



**Answer status:** Partially answered



10. Implementation availability
**Question**




- **Speaker:** Moderator

- **Start:** [01:19:04](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4744s)

- **End:** [01:19:08](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4748s)

- **Question:** Are there any implementations of SAFFU available that one could experiment with?



**Answer**


**Response segment 1**




- **Speaker:** Jake Williams

- **Start:** [01:19:12](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4752s)

- **End:** [01:19:41](https://www.youtube.com/watch?v=zL9B3eXq0gY&t=4781s)

- **Addresses:** 10

- **Answer:** Implementations will be available once the work is published. The delay is due to the significant effort required to build evaluation systems that meet the needs of these specific architectures, which differ from standard ones like GPT-2.



**Answer status:** Fully answered