Questions and Answers During the Video
1. Do models generalize differently from parameters vs. context?
**Question**




- **Speaker:** Andrew Lampinen

- **Start:** [00:04:43](https://www.youtube.com/watch?v=dJtHauhRasc&t=283s)

- **End:** [00:04:54](https://www.youtube.com/watch?v=dJtHauhRasc&t=294s)

- **Question:** Is it possible that the way that models generalize from information that they encounter in their context is different from how they generalize from information they've stored in their parameters?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:05:14](https://www.youtube.com/watch?v=dJtHauhRasc&t=314s)

- **End:** [00:06:50](https://www.youtube.com/watch?v=dJtHauhRasc&t=410s)

- **Addresses:** 1

- **Answer:** The speaker presents results from experiments comparing model performance on reversal and syllogistic tasks. Models fine-tuned on data (parametric learning) fail or perform at chance, whereas models with the data in context (in-context learning) achieve near 99% accuracy, demonstrating a clear difference in generalization capabilities.



**Answer status:** Fully answered



2. No context prompt clarification
**Question**




- **Speaker:** Audience member

- **Start:** [00:11:02](https://www.youtube.com/watch?v=dJtHauhRasc&t=662s)

- **End:** [00:11:08](https://www.youtube.com/watch?v=dJtHauhRasc&t=668s)

- **Question:** When you say no context, you just prompted prompted to like translate the unknown thing relying on the word knowledge in the model. Correct?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:11:09](https://www.youtube.com/watch?v=dJtHauhRasc&t=669s)

- **End:** [00:11:25](https://www.youtube.com/watch?v=dJtHauhRasc&t=685s)

- **Addresses:** 2

- **Answer:** The speaker confirms that in the "no context" sequences, the model is prompted with a label (like "codebook one") to tell it which knowledge to use, followed by the sequence to translate.



**Answer status:** Fully answered



3. Impact of increasing reversal data percentage
**Question**




- **Speaker:** Audience member

- **Start:** [00:12:04](https://www.youtube.com/watch?v=dJtHauhRasc&t=724s)

- **End:** [00:12:25](https://www.youtube.com/watch?v=dJtHauhRasc&t=745s)

- **Question:** So I'm I'm wondering if you try to also gradually increase what percentage of data that has you know reversal and see where do you get to the break point or so basically is it enough to just have 5% 10% of examples in those reversals.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:12:35](https://www.youtube.com/watch?v=dJtHauhRasc&t=755s)

- **End:** [00:13:11](https://www.youtube.com/watch?v=dJtHauhRasc&t=791s)

- **Addresses:** 3

- **Answer:** The speaker explains they did not test specific percentages, but suggests the outcome likely depends on the relative diversity of the data and the need for a minimal amount of structure to trigger structural processing.



**Answer status:** Partially answered



4. Language/Formalism in experiments
**Question**




- **Speaker:** Audience member

- **Start:** [00:13:14](https://www.youtube.com/watch?v=dJtHauhRasc&t=794s)

- **End:** [00:13:24](https://www.youtube.com/watch?v=dJtHauhRasc&t=804s)

- **Question:** Did you always encode these uh propositions in English? Did you try doing it in a more formal calculus? Uh, is there any ambiguity on?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:13:24](https://www.youtube.com/watch?v=dJtHauhRasc&t=804s)

- **End:** [00:14:12](https://www.youtube.com/watch?v=dJtHauhRasc&t=852s)

- **Addresses:** 4

- **Answer:** The speaker clarifies that while pre-trained model experiments used English, the experiments where models were trained from scratch used raw tokens. He notes these can be treated like formal statements or math operators and does not believe the format difference is a major factor.



**Answer status:** Fully answered



5. Statistical reasoning vs. co-occurrence
**Question**




- **Speaker:** Audience member

- **Start:** [00:20:18](https://www.youtube.com/watch?v=dJtHauhRasc&t=1218s)

- **End:** [00:20:25](https://www.youtube.com/watch?v=dJtHauhRasc&t=1225s)

- **Question:** I'm wondering if the word co-occurrences are boosted by some glimmer of a understanding better than chance or is it



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:21:10](https://www.youtube.com/watch?v=dJtHauhRasc&t=1270s)

- **End:** [00:22:04](https://www.youtube.com/watch?v=dJtHauhRasc&t=1324s)

- **Addresses:** 5

- **Answer:** The speaker defines word co-occurrence as a legitimate mode of generalization where models integrate info to infer structures. He argues that like humans, models may make mistakes on specific instances (like "penguins fly"), but statistical learning is useful in expectation.



**Answer status:** Fully answered



6. Compression and generalization
**Question**




- **Speaker:** Audience member

- **Start:** [00:22:13](https://www.youtube.com/watch?v=dJtHauhRasc&t=1333s)

- **End:** [00:22:24](https://www.youtube.com/watch?v=dJtHauhRasc&t=1344s)

- **Question:** Can we think of this as kind of about compression? Like when we see a statement in the forwards direction that's useful because seen in the training set, but the reverse is kind of lost in compression.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:22:25](https://www.youtube.com/watch?v=dJtHauhRasc&t=1345s)

- **End:** [00:23:21](https://www.youtube.com/watch?v=dJtHauhRasc&t=1401s)

- **Addresses:** 6

- **Answer:** The speaker agrees that compression can be useful for extracting structure, but highlights the tension where lossy compression may sacrifice information necessary for flexible generalization in certain scenarios.



**Answer status:** Fully answered



7. Retrieval augmented generation mechanism
**Question**




- **Speaker:** Audience member

- **Start:** [00:30:35](https://www.youtube.com/watch?v=dJtHauhRasc&t=1835s)

- **End:** [00:30:53](https://www.youtube.com/watch?v=dJtHauhRasc&t=1853s)

- **Question:** So it can still do that X to Z relationship that's missing just by pulling out X to Y and Y to Z in context every time that you ask a question.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:30:54](https://www.youtube.com/watch?v=dJtHauhRasc&t=1854s)

- **End:** [00:31:23](https://www.youtube.com/watch?v=dJtHauhRasc&t=1883s)

- **Addresses:** 7

- **Answer:** The speaker confirms that having information available in context, even if originally learned in parameters, allows models to use it more flexibly to answer questions.



**Answer status:** Fully answered



8. Extraction of pre-trained content
**Question**




- **Speaker:** Audience member

- **Start:** [00:31:24](https://www.youtube.com/watch?v=dJtHauhRasc&t=1884s)

- **End:** [00:31:31](https://www.youtube.com/watch?v=dJtHauhRasc&t=1891s)

- **Question:** Would it be fair to say you can extract the true content from pre-training quite well but just not relations?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:31:32](https://www.youtube.com/watch?v=dJtHauhRasc&t=1892s)

- **End:** [00:32:05](https://www.youtube.com/watch?v=dJtHauhRasc&t=1925s)

- **Addresses:** 8

- **Answer:** The speaker explains that models can extract content well if cued correctly in the forward direction, but they lack the ability to reverse relations unless the information is already in context.



**Answer status:** Fully answered



9. Augmentation vs. RL reasoning traces
**Question**




- **Speaker:** Audience member

- **Start:** [00:36:06](https://www.youtube.com/watch?v=dJtHauhRasc&t=2166s)

- **End:** [00:36:10](https://www.youtube.com/watch?v=dJtHauhRasc&t=2170s)

- **Question:** identical the the augmentation uh so this is different because the augmentations was at train time.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:36:13](https://www.youtube.com/watch?v=dJtHauhRasc&t=2173s)

- **End:** [00:36:31](https://www.youtube.com/watch?v=dJtHauhRasc&t=2191s)

- **Addresses:** 9

- **Answer:** The speaker distinguishes the two methods: train-time augmentation involves generating traces when the information is available, whereas the RL method forces the model to learn to extract relevant information on its own.



**Answer status:** Fully answered



10. Ablation study: context size and parameters
**Question**




- **Speaker:** Audience member

- **Start:** [00:45:58](https://www.youtube.com/watch?v=dJtHauhRasc&t=2758s)

- **End:** [00:46:12](https://www.youtube.com/watch?v=dJtHauhRasc&t=2772s)

- **Question:** I was wondering do you have any ablation study or sensitivity towards contact size um and billion of parameters and also sparsity and how do they kind of impact or influence your uh results?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:46:13](https://www.youtube.com/watch?v=dJtHauhRasc&t=2773s)

- **End:** [00:47:41](https://www.youtube.com/watch?v=dJtHauhRasc&t=2861s)

- **Addresses:** 10

- **Answer:** The speaker notes results are model-dependent. He references an ablation in their paper where names were replaced with nonsense words, significantly reducing performance, which he attributes to retrieval being content-sensitive rather than just a context length effect.



**Answer status:** Partially answered



11. Real-time weight updates vs. memory retrieval
**Question**




- **Speaker:** Audience member

- **Start:** [00:49:15](https://www.youtube.com/watch?v=dJtHauhRasc&t=2955s)

- **End:** [00:49:55](https://www.youtube.com/watch?v=dJtHauhRasc&t=2995s)

- **Question:** can we do um can we update the weight while you're learning and some memory can we update that in real time and what's what's the I know I I know of course is trying to do something like that but they're not it's not real time real time between those.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:50:18](https://www.youtube.com/watch?v=dJtHauhRasc&t=3018s)

- **End:** [00:52:56](https://www.youtube.com/watch?v=dJtHauhRasc&t=3176s)

- **Addresses:** 11

- **Answer:** The speaker explains the necessity of slow learning for the cortex (parametric system) to integrate data. He compares this to episodic memory (hippocampus), suggesting that explicit retrieval or replay is necessary because large weight updates on single experiences can cause interference with existing knowledge.



**Answer status:** Fully answered



12. Generalizing eggs logic
**Question**




- **Speaker:** Audience member

- **Start:** [00:55:27](https://www.youtube.com/watch?v=dJtHauhRasc&t=3327s)

- **End:** [00:56:08](https://www.youtube.com/watch?v=dJtHauhRasc&t=3368s)

- **Question:** if I understood correctly in pre-training you have like two facts like fish lay eggs, chicken lay eggs. And then if it's time you go fish and chicken are like each other in that blank it will never say lay eggs.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:56:09](https://www.youtube.com/watch?v=dJtHauhRasc&t=3369s)

- **End:** [00:56:24](https://www.youtube.com/watch?v=dJtHauhRasc&t=3384s)

- **Addresses:** 12

- **Answer:** The speaker says it depends on the corpus statistics, but agrees that in many cases the model won't generalize that logic.



**Answer status:** Fully answered



13. Training on abstract sequences
**Question**




- **Speaker:** Audience member

- **Start:** [00:56:27](https://www.youtube.com/watch?v=dJtHauhRasc&t=3387s)

- **End:** [00:56:45](https://www.youtube.com/watch?v=dJtHauhRasc&t=3405s)

- **Question:** you could train the model on like completely abstract sequences and it would get all the generalization capabilities you could ever get in the parameters. Yeah. So you have like a copyright free pre-training corpus that's made up of nonsense words.



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:56:48](https://www.youtube.com/watch?v=dJtHauhRasc&t=3408s)

- **End:** [00:58:57](https://www.youtube.com/watch?v=dJtHauhRasc&t=3537s)

- **Addresses:** 13

- **Answer:** The speaker acknowledges that pre-training on formal languages can help, but emphasizes that learning the statistical structure of natural language is beneficial. He explains that content effects in reasoning are similar between humans and language models.



**Answer status:** Fully answered



14. Hippocampus analogy similarity vs. breakdown
**Question**




- **Speaker:** Audience member

- **Start:** [00:59:04](https://www.youtube.com/watch?v=dJtHauhRasc&t=3544s)

- **End:** [00:59:33](https://www.youtube.com/watch?v=dJtHauhRasc&t=3573s)

- **Question:** what do you think is from what you've seen the coolest like um similarity between human brains and natural learning and machine learning? And then secondly where exactly do you think this metaphor kind of breaks down?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [00:59:34](https://www.youtube.com/watch?v=dJtHauhRasc&t=3574s)

- **End:** [01:03:22](https://www.youtube.com/watch?v=dJtHauhRasc&t=3802s)

- **Addresses:** 14

- **Answer:** The speaker highlights the similarity between transformer attention and hippocampal similarity-based lookup as a cool instance of similar computational properties despite different implementations. He notes the metaphor breaks down regarding implementation, the scale of lifetime experience storage, and the generative, potentially confabulating, nature of human memory.



**Answer status:** Fully answered



15. Behavioral constitution vs. context matching
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:27](https://www.youtube.com/watch?v=dJtHauhRasc&t=3807s)

- **End:** [01:03:39](https://www.youtube.com/watch?v=dJtHauhRasc&t=3819s)

- **Question:** for behavioral do you think context will ever match the training?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [01:03:42](https://www.youtube.com/watch?v=dJtHauhRasc&t=3822s)

- **End:** [01:05:32](https://www.youtube.com/watch?v=dJtHauhRasc&t=3932s)

- **Addresses:** 15

- **Answer:** The speaker expresses that models are good at distinguishing situations and context-sensitive, suggesting that while in-context information can guide behavior, the full scope of how training shapes model behavior is distinct.



**Answer status:** Fully answered



16. Comparing training investment vs. in-context
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:36](https://www.youtube.com/watch?v=dJtHauhRasc&t=3936s)

- **End:** [01:05:47](https://www.youtube.com/watch?v=dJtHauhRasc&t=3947s)

- **Question:** How much you should invest in training or how many and how much of it can be offset or assisted by actually in contact. Have you done such studies like comparing you know tradeoffs and analysis for such data?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [01:05:53](https://www.youtube.com/watch?v=dJtHauhRasc&t=3953s)

- **End:** [01:07:34](https://www.youtube.com/watch?v=dJtHauhRasc&t=4054s)

- **Addresses:** 16

- **Answer:** The speaker states he has not published on this, but notes that researchers are looking at trade-offs beyond standard scaling laws—considering training compute vs. inference compute and testing performance—and that optimal scaling will depend on the specific task requirements.



**Answer status:** Fully answered



17. Trade-offs of bootstrap augmentation
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:36](https://www.youtube.com/watch?v=dJtHauhRasc&t=4056s)

- **End:** [01:07:51](https://www.youtube.com/watch?v=dJtHauhRasc&t=4071s)

- **Question:** So you talk about [clears throat] offline augmenting the training data. Did you look into like that's lifting yourself up from your own bootstraps, right? making the model better without much information. What you probe what the tradeoffs are of doing that. What does it get worse in?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [01:07:58](https://www.youtube.com/watch?v=dJtHauhRasc&t=4078s)

- **End:** [01:09:42](https://www.youtube.com/watch?v=dJtHauhRasc&t=4182s)

- **Addresses:** 17

- **Answer:** The speaker identifies inference cost as one trade-off. He also mentions the risk of distorting existing knowledge, and that regularization methods are typically used to mitigate this drift.



**Answer status:** Fully answered



18. Satisfaction with prompt choice
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:43](https://www.youtube.com/watch?v=dJtHauhRasc&t=4183s)

- **End:** [01:10:04](https://www.youtube.com/watch?v=dJtHauhRasc&t=4204s)

- **Question:** Follow you satisfied with your choice of prompt for the generation of the augmented training data because you want to have some poor knowledge of the task you're trying to improve its performance on. So you're kind of cheating a little bit. You're cheating to the point where you literally told it the answers. You have to choose something in between those points. Is it satisfying to understand?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Lampinen

- **Start:** [01:10:05](https://www.youtube.com/watch?v=dJtHauhRasc&t=4205s)

- **End:** [01:12:13](https://www.youtube.com/watch?v=dJtHauhRasc&t=4333s)

- **Addresses:** 18

- **Answer:** The speaker explains they performed prompt ablation and found it mattered less than expected. He admits the prompts are tied to factual/entity settings and that achieving fully general augmentation for tasks like math reasoning is a hard, ongoing problem.



**Answer status:** Fully answered