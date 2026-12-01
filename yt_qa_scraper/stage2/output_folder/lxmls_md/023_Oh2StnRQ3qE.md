Questions and Answers During the Video
1. How are weights chosen for prompt ensembling?
**Question**




- **Speaker:** Audience member

- **Start:** [00:14:43](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=883s)

- **End:** [00:14:46](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=886s)

- **Question:** How are the weights chosen?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:14:46](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=886s)

- **End:** [00:15:15](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=915s)

- **Addresses:** How weights are chosen in prompt ensembling.

- **Answer:** The weights are chosen by maximizing the log probability of getting the correct answer using some training data.



**Answer status:** Fully answered



2. Generalization over relations in prompting
**Question**




- **Speaker:** Audience member

- **Start:** [00:16:58](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1018s)

- **End:** [00:17:07](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1027s)

- **Question:** Do we need training data associated with each relation, or can we generalize over relations based on other relations?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:17:08](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1028s)

- **End:** [00:17:49](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1069s)

- **Addresses:** Generalization of prompt-based methods across relations.

- **Answer:** Yes, the current method requires training data for each relation. There isn't an easy way to avoid having at least some examples for other relations, though one might be able to bootstrap or use the name of the relation as a prompt.



**Answer status:** Fully answered



3. Why does manual plus paraphrase provide better accuracy?
**Question**




- **Speaker:** Audience member

- **Start:** [00:22:04](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1324s)

- **End:** [00:22:06](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1326s)

- **Question:** Why do you think that manual plus paraphrasing gave a better accuracy?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:22:08](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1328s)

- **End:** [00:23:04](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1384s)

- **Addresses:** Reasons for improved accuracy with manual plus paraphrasing prompts.

- **Answer:** The better accuracy in the oracle and ensemble cases is attributed to having more diversity in the prompts.



**Answer status:** Fully answered



4. Significance testing and reproducibility considerations
**Question**




- **Speaker:** Audience member

- **Start:** [00:23:10](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1390s)

- **End:** [00:23:25](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1405s)

- **Question:** Are there any extra considerations to make for significance testing and reproducibility when using prompts to solve a task?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:23:26](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1406s)

- **End:** [00:24:20](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1460s)

- **Addresses:** Significance testing and reproducibility in prompt-based tasks.

- **Answer:** You should perform normal significance tests over accuracy gains. For reproducibility, you should release all prompts, which they did by creating the 'Alpaca' data set. He noted that recent work suggests prompt design involves significant experimentation.



**Answer status:** Fully answered



5. Data augmentation via paraphrasing in pre-training
**Question**




- **Speaker:** Audience member

- **Start:** [00:24:56](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1496s)

- **End:** [00:25:04](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1504s)

- **Question:** Can we do data augmentation by rephrasing every time with manual prompts in pre-training?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:25:04](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1504s)

- **End:** [00:25:34](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1534s)

- **Addresses:** Using paraphrased data augmentation during pre-training.

- **Answer:** He was not aware of any work that has done this, but agrees that paraphrasing data during training to make models more robust to lexical variations is an interesting idea.



**Answer status:** Fully answered



6. How to deal with prompt ambiguity
**Question**




- **Speaker:** Audience member

- **Start:** [00:25:54](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1554s)

- **End:** [00:26:01](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1561s)

- **Question:** How to deal with ambiguities in the prompt questions in the cases where the problem can have two or more correct responses?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:26:03](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1563s)

- **End:** [00:27:51](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1671s)

- **Addresses:** Handling one-to-many relations and ambiguities in prompting.

- **Answer:** For one-to-many relations, they treated any permissible answer as correct and considered aliases of entities. Ideally, methods for finding the ideal prompt seek a balance of specificity, and prompt ensembling helps rule out incorrect answers.



**Answer status:** Fully answered



7. Pre-training on other tasks for language modeling
**Question**




- **Speaker:** Audience member

- **Start:** [00:27:53](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1673s)

- **End:** [00:28:08](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1688s)

- **Question:** Why do all the larger models train on language modeling as a primary task, and are there methods that are trained on other tasks and achieved good results on language modeling?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:28:09](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1689s)

- **End:** [00:30:44](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1844s)

- **Addresses:** Training tasks for language models.

- **Answer:** Language modeling is used because it has the least stringent data requirements. While some models use representations to solve other tasks or incorporate multi-task training (like natural language inference), he was not aware of strong examples where training on other tasks improves performance on pure language modeling itself.



**Answer status:** Fully answered



8. Can probing help understand model failure?
**Question**




- **Speaker:** Audience member

- **Start:** [00:31:33](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1893s)

- **End:** [00:31:42](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1902s)

- **Question:** Can all these probing methods help understand what the model does not do well?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:31:42](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1902s)

- **End:** [00:32:55](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=1975s)

- **Addresses:** Using probes to identify model weaknesses.

- **Answer:** Yes, if you have a suite of probes for different types of knowledge or tasks, observing where the model fails consistently identifies areas it does not handle well.



**Answer status:** Fully answered



9. Explanation for NoBERT vs others
**Question**




- **Speaker:** Audience member

- **Start:** [00:34:49](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2089s)

- **End:** [00:34:51](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2091s)

- **Question:** How do I explain the difference between NoBERT and the other two models?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:34:52](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2092s)

- **End:** [00:35:12](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2112s)

- **Addresses:** Performance differences between language models.

- **Answer:** It was likely due to it being trained on less data or not in a way conducive to answering these queries, but this was not researched deeply.



**Answer status:** Fully answered



10. AutoPrompt implementation details
**Question**




- **Speaker:** Audience member

- **Start:** [00:38:43](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2323s)

- **End:** [00:38:53](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2333s)

- **Question:** How do you choose the number of slots allocated for the triggers, and are all the generated prompts non-natural?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:38:57](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2337s)

- **End:** [00:39:41](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=2381s)

- **Addresses:** AutoPrompt methodology.

- **Answer:** The number of slots is a hyperparameter chosen based on accuracy. The prompts shown in the cited paper were unnatural, likely because there were no constraints to force naturalness.



**Answer status:** Fully answered



11. Optimization of ensemble weights without known queries
**Question**




- **Speaker:** Moderator

- **Start:** [00:58:07](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3487s)

- **End:** [00:58:26](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3506s)

- **Question:** What happens if the language models don't know those queries that are used to optimize the ensemble weights?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:58:31](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3511s)

- **End:** [00:58:58](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3538s)

- **Addresses:** Optimization behavior when models lack factual knowledge.

- **Answer:** Because the model predicts over the entire vocabulary, you are optimizing the probability of the correct answer even if the model has no chance of getting it right.



**Answer status:** Fully answered



12. Does prompt optimization measure knowledge?
**Question**




- **Speaker:** Moderator

- **Start:** [00:59:00](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3540s)

- **End:** [00:59:34](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3574s)

- **Question:** Is optimizing prompts really measuring what models know, or should it be the expected value over semantically equivalent prompts?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [00:59:40](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3580s)

- **End:** [01:00:46](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3646s)

- **Addresses:** Theoretical basis of measuring model knowledge via prompt optimization.

- **Answer:** They defined it similarly to an expected or weighted average. The goal was to get the best lower bound estimate of what the model knows by maximizing accuracy.



**Answer status:** Fully answered



13. Can calibration and prompt ensembling be combined?
**Question**




- **Speaker:** Audience member

- **Start:** [01:00:55](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3655s)

- **End:** [01:01:02](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3662s)

- **Question:** Can we put calibration and prompt ensemble together to get close to oracle performance?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [01:01:04](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3664s)

- **End:** [01:01:25](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3685s)

- **Addresses:** Combining calibration and ensembling techniques.

- **Answer:** He states they did not try this combination, but imagines it would likely improve accuracy.



**Answer status:** Partially answered



14. Reasoning in deep neural models
**Question**




- **Speaker:** Audience member

- **Start:** [01:01:30](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3690s)

- **End:** [01:01:54](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3714s)

- **Question:** Do I think that we can achieve high-level reasoning directly through deep neural models, or do we need to include a reasoning system?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [01:01:57](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3717s)

- **End:** [01:04:41](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3881s)

- **Addresses:** Potential for high-level reasoning in LLMs.

- **Answer:** In theory, transformers are universal approximators and could do anything. In practice, they often fail because they don't necessarily need reasoning to predict the next word. He suggests tackling this by incorporating symbolic components or generating massive amounts of data that require multi-step reasoning.



**Answer status:** Fully answered



15. ECE formula requirements and re-ranking
**Question**




- **Speaker:** Audience member

- **Start:** [01:04:43](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3883s)

- **End:** [01:05:32](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3932s)

- **Question:** In the ECE formula, is it compulsory to use accuracy as opposed to precision/recall, and how can calibration be distinguished from re-ranking?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [01:05:34](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3934s)

- **End:** [01:06:22](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3982s)

- **Addresses:** Metrics for Expected Calibration Error (ECE) and relationship between calibration and re-ranking.

- **Answer:** Accuracy is part of the ECE definition. Some calibration methods change ranks, while others (like temperature scaling) do not change output rankings.



**Answer status:** Fully answered



16. How to find the papers
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:24](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3984s)

- **End:** [01:06:30](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3990s)

- **Question:** What is the link to the paper to read more on it?



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [01:06:30](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=3990s)

- **End:** [01:06:55](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=4015s)

- **Addresses:** Finding the research papers.

- **Answer:** The links are on his website's publications page, and the organizers will distribute the slides.



**Answer status:** Fully answered



17. Calibration and harmful model output
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:02](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=4022s)

- **End:** [01:07:18](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=4038s)

- **Question:** Confidence shouldn't change inference much in the case of temperature variation tuning, which shouldn't prevent the model from predicting harmful responses.



**Answer**


**Response segment 1**




- **Speaker:** Graham Neubig

- **Start:** [01:07:19](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=4039s)

- **End:** [01:07:44](https://www.youtube.com/watch?v=Oh2StnRQ3qE&t=4064s)

- **Addresses:** Using calibration to mitigate harmful model outputs.

- **Answer:** The idea is to use calibration to know how confident the model is, and then add a post-hoc filter to prevent it from providing an answer if it isn't confident enough.



**Answer status:** Fully answered