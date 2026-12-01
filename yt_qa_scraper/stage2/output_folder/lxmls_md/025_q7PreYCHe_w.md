Questions and Answers During the Video
1. Should I take questions now or continue?
**Question**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:31:47](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1907s)

- **End:** [00:31:54](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1914s)

- **Question:** The presenter asks the organizer whether he should pause to take questions now or continue with the rest of his presentation.



**Answer**


**Response segment 1**




- **Speaker:** Organizer

- **Start:** [00:31:54](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1914s)

- **End:** [00:31:59](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1919s)

- **Addresses:** The speaker is given the option to choose either to take questions now or at the end.

- **Answer:** The organizer informs the presenter that he may choose whether to take questions now or at the end.



**Answer status:** Fully answered.



2. Clarification on auto-regressive models
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:32:07](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1927s)

- **End:** [00:32:11](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1931s)

- **Question:** The audience asks for a definition of "auto-regressive."



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:32:12](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1932s)

- **End:** [00:32:21](https://www.youtube.com/watch?v=q7PreYCHe_w&t=1941s)

- **Addresses:** Defines the meaning of "auto-regressive."

- **Answer:** It means conditioning on the context that you have already produced, specifically taking the model's own self-predictions into account.



**Answer status:** Fully answered.



3. Why does pseudo-labeling improve performance?
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:33:56](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2036s)

- **End:** [00:34:00](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2040s)

- **Question:** Does pseudo-labeling improve performance, and why?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:34:00](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2040s)

- **End:** [00:34:55](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2095s)

- **Addresses:** Explains the intuition behind why pseudo-labeling works.

- **Answer:** Pseudo-labeling acts to simplify the training dataset. The output from a teacher model generates lower entropy, less variance, and more consistent length in training data. Training a student on this simplified data allows it to inherit the teacher's benefits without needing to handle the original outlier cases.



**Answer status:** Fully answered.



4. Can the model take larger context into account?
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:35:00](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2100s)

- **End:** [00:35:08](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2108s)

- **Question:** Can the model take a larger context into account, such as conditioning on more than just the previous word?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:35:08](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2108s)

- **End:** [00:35:51](https://www.youtube.com/watch?v=q7PreYCHe_w&t=2151s)

- **Addresses:** Explains limitations and capabilities of target-side versus source-side context.

- **Answer:** In terms of target-side dependencies, the model currently described cannot take into account longer target context. However, it can potentially account for longer source context. Because of the nature of transformer attention, all source words are essentially equidistant from the target words being generated.



**Answer status:** Fully answered.



5. Is search pruning common in BERT-based MT systems?
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:53:22](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3202s)

- **End:** [00:53:32](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3212s)

- **Question:** Is it common practice in state-of-the-art BERT-based machine translation systems to add a search pruning algorithm?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:53:32](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3212s)

- **End:** [00:54:28](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3268s)

- **Addresses:** Clarifies the use of BERT in machine translation and the universality of beam search.

- **Answer:** BERT is not the state-of-the-art for machine translation; transformers are used instead. Beam search is universally common in translation systems to produce output, a process similar to unconditional text generation tasks like GPT.



**Answer status:** Fully answered.



6. Can lattice decoding be applied to full research settings?
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:54:32](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3272s)

- **End:** [00:54:51](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3291s)

- **Question:** Would it make sense to apply lattice decoding to a full research setting instead of beam search, especially with a large context window?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:54:51](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3291s)

- **End:** [00:56:10](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3370s)

- **Addresses:** Explains the challenges of scaling lattice decoding to large contexts.

- **Answer:** The current lattice decoding algorithm relies on pre-computing scores for all possible pairs of words, which is computationally feasible for bi-grams. However, looking at all possible previous words makes the matrix exponentially large, making the approach intractable without defaulting to something like beam search, though there may be approximations worth exploring.



**Answer status:** Fully answered.



7. What is the right direction for developing generation models?
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:56:13](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3373s)

- **End:** [00:56:21](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3381s)

- **Question:** What is the right direction to pursue for developing language generation models?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:56:21](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3381s)

- **End:** [00:57:30](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3450s)

- **Addresses:** Discusses the bottleneck of faithfulness in generation.

- **Answer:** Language generation is currently bottlenecked by faithfulness. Models are fluent and high-scoring, but they lack precise faithfulness. Research should focus on evaluating and guaranteeing the precision/faithfulness of generation, rather than relying solely on word-overlap metrics.



**Answer status:** Fully answered.



8. Biggest challenge for edge environments?
**Question**




- **Speaker:** Audience member (via chat/moderator)

- **Start:** [00:57:34](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3454s)

- **End:** [00:57:39](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3459s)

- **Question:** What is the biggest challenge when working on the edge compared to traditional environments?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:57:40](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3460s)

- **End:** [00:58:38](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3518s)

- **Addresses:** Discusses the significance of power and energy constraints.

- **Answer:** Many researchers underestimate energy and power consumption, focusing too heavily on speed and model size. Loading parameters onto a chip is the primary energy cost; therefore, using fewer parameters or fewer dynamic parameters is the most beneficial strategy for edge hardware.



**Answer status:** Fully answered.



9. Does Markov Transformer reduce hallucinations?
**Question**




- **Speaker:** Andre (Audience member)

- **Start:** [00:58:47](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3527s)

- **End:** [00:59:18](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3558s)

- **Question:** Does the Markov Transformer have less propensity for hallucinating or other critical mistakes common in auto-regressive models, and have other metrics beyond BLEU been used?



**Answer**


**Response segment 1**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [00:59:18](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3558s)

- **End:** [01:00:13](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3613s)

- **Addresses:** Discusses the relationship between context, mistakes, and model hallucination.

- **Answer:** The researchers looked at word repetition as a metric. Decoding with longer context does better at eliminating mistakes. The speaker notes he rarely sees hallucinations in translation compared to summarization or unconditional generation, but acknowledges the need for further experiment on whether the model vs. inference causes these errors.



**Response segment 2**




- **Speaker:** Andre (Audience member)

- **Start:** [01:00:26](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3626s)

- **End:** [01:00:47](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3647s)

- **Addresses:** Argues that hallucinations do occur in translation and asks if the model properties might solve this.

- **Answer:** Andre notes that hallucinations happen frequently in low-resource translation and wonders if the exact search in the presenter's model avoids error propagation issues seen in beam search.



**Response segment 3**




- **Speaker:** Alexander Rush (Presenter)

- **Start:** [01:00:48](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3648s)

- **End:** [01:01:23](https://www.youtube.com/watch?v=q7PreYCHe_w&t=3683s)

- **Addresses:** Acknowledges the suggestion.

- **Answer:** The presenter agrees to test it and notes the distinction between the modeling (Markov Transformer) and the inference (cascaded generation), but admits he does not yet know which component would fix the error.



**Answer status:** Partially answered.