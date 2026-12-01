Questions and Answers During the Video
1. Handling multiple embeddings for subwords
**Question**




- **Speaker:** Audience member

- **Start:** [00:09:28](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=568s)

- **End:** [00:09:33](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=573s)

- **Question:** If we have three embeddings for tasty, do we just add them together?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:09:34](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=574s)

- **End:** [00:10:08](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=608s)

- **Addresses:** The question about how to represent multiple subword embeddings.

- **Answer:** The presenter explains that when processing the sequence, the subwords are separate tokens. Depending on the desired task, one might average the contextual representations of the tokens or look at the last one, though the exact approach can vary.



**Answer status:** Fully answered



2. Determining subword split points
**Question**




- **Speaker:** Audience member

- **Start:** [00:10:11](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=611s)

- **End:** [00:10:14](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=614s)

- **Question:** How do you know where to split?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:10:15](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=615s)

- **End:** [00:11:00](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=660s)

- **Addresses:** How the model decides where to perform subword tokenization.

- **Answer:** Splitting is based on the vocabulary learned by combining co-occurring adjacent character strings. During tokenization, the model attempts to maximize the use of the largest possible subwords found in the vocabulary.



**Answer status:** Fully answered



3. Handling punctuation in subword models
**Question**




- **Speaker:** Audience member

- **Start:** [00:11:00](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=660s)

- **End:** [00:11:05](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=665s)

- **Question:** Do people make use of punctuation in the character set? How do people do it?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:11:06](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=666s)

- **End:** [00:12:05](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=725s)

- **Addresses:** Whether and how punctuation is included in tokenization.

- **Answer:** Punctuation is treated as part of the text. Models are trained on unprocessed text to reflect real-world usage, so punctuation symbols and sequences (like ellipses or hyphens) can become their own vocabulary items.



**Answer status:** Fully answered



4. Distinguishing between full-word and subword tokens
**Question**




- **Speaker:** Audience member

- **Start:** [00:12:11](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=731s)

- **End:** [00:12:21](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=741s)

- **Question:** Does the system treat words that are themselves the whole word versus words that are pieces any differently?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:12:22](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=742s)

- **End:** [00:12:37](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=757s)

- **Addresses:** Whether the model differentiates based on token type.

- **Answer:** The system does not treat them differently; all tokens are simply indices into the embedding vocabulary matrix.



**Answer status:** Fully answered



5. Handling long words in subword vocabularies
**Question**




- **Speaker:** Audience member

- **Start:** [00:12:41](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=761s)

- **End:** [00:12:48](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=768s)

- **Question:** What happens to very long words that are relatively common if you are building up from the same character all the way up?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:12:49](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=769s)

- **End:** [00:13:21](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=801s)

- **Addresses:** The inclusion of long, common words in the subword vocabulary.

- **Answer:** Statistics dictate the vocabulary; if a long word is sufficiently common, it will appear as an item in the vocabulary regardless of its length. The intuition is to identify commonly co-occurring substrings independently of length.



**Answer status:** Fully answered



6. Balancing subword frequency and length
**Question**




- **Speaker:** Audience member

- **Start:** [00:13:36](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=816s)

- **End:** [00:14:02](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=842s)

- **Question:** How does it weigh the frequency of a subword versus the length of it (when choosing how to split)?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:14:02](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=842s)

- **End:** [00:14:52](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=892s)

- **Addresses:** The decision-making process for splitting words when multiple subword options exist.

- **Answer:** The goal is to use the smallest number of subwords because long sequences are a bottleneck in Transformers. The model prioritizes larger, existing vocabulary items over splitting them into many smaller, common pieces.



**Answer status:** Fully answered



7. Lack of annotation in non-English languages
**Question**




- **Speaker:** Audience member

- **Start:** [00:27:08](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1628s)

- **End:** [00:27:14](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1634s)

- **Question:** You said we didn't have much data in other languages. What do you mean by that, was it just text in that language?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:27:14](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1634s)

- **End:** [00:28:03](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1683s)

- **Addresses:** Clarification on the type of data available for non-English languages.

- **Answer:** Yes, it is just raw text. Language model pre-training does not require manual annotations; the existence of natural text provides the necessary input-output pairs. However, most languages do not have the massive volume of data available for English.



**Answer status:** Fully answered



8. Embedding per word in pre-trained models
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:07](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1687s)

- **End:** [00:28:12](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1692s)

- **Question:** If you're pre-training the entire thing, do you still only have one vector representation per word?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:28:12](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1692s)

- **End:** [00:28:47](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1727s)

- **Addresses:** Whether the input maintains a single non-contextual vector per word.

- **Answer:** Yes, there is one non-contextual input vector per word in the vocabulary embedding matrix. The contextual representation is generated by the Transformer layers processing the input sequence.



**Answer status:** Fully answered



9. Metrics for evaluating pre-trained models
**Question**




- **Speaker:** Audience member

- **Start:** [00:28:48](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1728s)

- **End:** [00:29:02](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1742s)

- **Question:** What sort of metric would you use to evaluate pre-trained models since it's supposed to be so general?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:29:02](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1742s)

- **End:** [00:29:08](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1748s)

- **Addresses:** Metrics for general-purpose model evaluation.

- **Answer:** The presenter indicates that various specific evaluation tasks will be covered later in the lecture.



**Answer status:** Partially answered



10. Influence of the optimizer on fine-tuning
**Question**




- **Speaker:** Audience member

- **Start:** [00:31:50](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1910s)

- **End:** [00:31:55](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1915s)

- **Question:** What if we were to use a different optimizer, how would that change the results?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:31:56](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1916s)

- **End:** [00:32:20](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1940s)

- **Addresses:** Effect of choosing different optimizers.

- **Answer:** First-order methods like Adam or Adagrad generally exhibit very similar properties. Other types of optimization are rarely used in this context.



**Answer status:** Fully answered



11. Efficiency of the pre-train/fine-tune paradigm
**Question**




- **Speaker:** Audience member

- **Start:** [00:32:22](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1942s)

- **End:** [00:32:40](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1960s)

- **Question:** Why does the pre-trained fine-tuned paradigm work better than just making the model more powerful, adding more layers, and adding more data to just the fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:32:42](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1962s)

- **End:** [00:33:16](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=1996s)

- **Addresses:** Superiority of pre-training over training from scratch.

- **Answer:** The primary reason is the vast scale of unlabeled pre-training data (trillions of words) compared to the limited amount of high-quality labeled data (millions of words) available for specific tasks.



**Answer status:** Fully answered



12. Prioritizing fine-tuning over pre-training data
**Question**




- **Speaker:** Audience member

- **Start:** [00:34:42](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2082s)

- **End:** [00:34:50](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2090s)

- **Question:** How do you get across to the model that the fine-tuning task is what I care about when there is so much more pre-training data?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:34:52](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2092s)

- **End:** [00:35:30](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2130s)

- **Addresses:** Directing model focus during fine-tuning.

- **Answer:** The model is initialized with the parameters learned during pre-training, and then fine-tuned on the specific task. During this phase, the gradient updates move the parameters to perform well on the labeled task.



**Answer status:** Fully answered



13. Masking strategy for Encoders
**Question**




- **Speaker:** Audience member

- **Start:** [00:39:46](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2386s)

- **End:** [00:39:58](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2398s)

- **Question:** Do we just choose words randomly to mask out or is there a scheme?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:39:58](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2398s)

- **End:** [00:40:02](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2402s)

- **Addresses:** Masking methodologies.

- **Answer:** Mostly random masking is used, though a slightly more complex scheme will be discussed shortly.



**Answer status:** Fully answered



14. Element-wise vs. concatenated embeddings
**Question**




- **Speaker:** Audience member

- **Start:** [00:44:32](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2672s)

- **End:** [00:44:42](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2682s)

- **Question:** For these plus signs, do we concatenate the vectors or do element-wise addition?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:44:43](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2683s)

- **End:** [00:45:03](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2703s)

- **Addresses:** Implementation of embedding summation.

- **Answer:** Element-wise addition is used. Keeping the dimensions consistent throughout the network simplifies the architecture.



**Answer status:** Fully answered



15. The utility of next-sentence prediction
**Question**




- **Speaker:** Audience member

- **Start:** [00:45:07](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2707s)

- **End:** [00:45:10](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2710s)

- **Question:** Why was the next-sentence prediction not necessary?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:45:10](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2710s)

- **End:** [00:46:13](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2773s)

- **Addresses:** Why next-sentence prediction was eventually abandoned.

- **Answer:** It reduces the effective context length for training. It has also been shown that these models are generally poor at the task.



**Answer status:** Fully answered



16. Why use next-sentence prediction initially?
**Question**




- **Speaker:** Audience member

- **Start:** [00:46:44](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2804s)

- **End:** [00:46:50](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2810s)

- **Question:** Why do we need to do next-sentence prediction, what about just masking and predicting?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:46:51](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2811s)

- **End:** [00:47:32](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=2852s)

- **Addresses:** The original motivation for next-sentence prediction.

- **Answer:** It was theorized to teach the network pairwise long-distance coherence, which is relevant for many NLP tasks. The authors believed it would be useful, but subsequent research showed it was unnecessary.



**Answer status:** Fully answered



17. Correlating hidden values to prediction tasks
**Question**




- **Speaker:** Audience member

- **Start:** [00:50:24](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3024s)

- **End:** [00:50:41](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3041s)

- **Question:** How do we correlate those hidden values (from the encoder) to the words that we are trying to test against?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [00:50:42](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3042s)

- **End:** [00:51:20](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=3080s)

- **Addresses:** Mapping encoder hidden states to final task outputs.

- **Answer:** The encoder generates contextualized hidden states for each token. These are used in classification heads, where the hidden state is multiplied by the embedding matrix (a linear transformation) to produce predictions.



**Answer status:** Fully answered



18. Potential of ChatGPT-like models for programming
**Question**




- **Speaker:** Audience member

- **Start:** [01:15:05](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4505s)

- **End:** [01:15:13](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4513s)

- **Question:** Has anyone tried benchmarking GPT for programming tasks, how accurate is it?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [01:15:14](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4514s)

- **End:** [01:15:58](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4558s)

- **Addresses:** Benchmarking GPT for programming and code generation.

- **Answer:** Yes, there are many examples of using GPT for programming. Modern state-of-the-art competitive programming bots are based on language modeling, and many of the best systems use pre-trained language models.



**Answer status:** Fully answered



19. Basis of GitHub Copilot
**Question**




- **Speaker:** Audience member

- **Start:** [01:15:59](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4559s)

- **End:** [01:16:03](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4563s)

- **Question:** Is this the basis for what GitHub Copilot is going to do?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [01:16:03](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4563s)

- **End:** [01:16:14](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4574s)

- **Addresses:** Whether the lecture's content underpins GitHub Copilot.

- **Answer:** Yes, it is based on these ideas.



**Answer status:** Fully answered



20. Strategy when having both general and task-specific data
**Question**




- **Speaker:** Audience member

- **Start:** [01:16:16](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4576s)

- **End:** [01:16:30](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4590s)

- **Question:** What if you have a large amount of general data and a large amount of task-specific data? When is it better to train a new model for that vs. get data from both?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [01:16:31](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4591s)

- **End:** [01:17:18](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4638s)

- **Addresses:** Dealing with significant amounts of task-specific data.

- **Answer:** It is rarely better to train from scratch. The recommended approach is three-part training: pre-train on a broad corpus, continue pre-training using language modeling on the unlabeled version of the task-specific data, and then perform the final stage of fine-tuning.



**Answer status:** Fully answered



21. Emergent task performance without fine-tuning
**Question**




- **Speaker:** Audience member

- **Start:** [01:17:30](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4650s)

- **End:** [01:17:39](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4659s)

- **Question:** Are there a lot of instances where a pre-trained model can do some tasks not seen before without fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (John Hewitt)

- **Start:** [01:17:40](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4660s)

- **End:** [01:18:32](https://www.youtube.com/watch?v=DGfCRXuNA2w&t=4712s)

- **Addresses:** Zero-shot or few-shot capability of pre-trained models.

- **Answer:** It is unclear if tasks are truly "unseen" because large models may have encountered similar data during pre-training. However, these models are remarkably capable of recombining knowledge and patterns from their training data to solve novel problems.



**Answer status:** Fully answered