Questions and Answers During the Video
1. Defining Small/Medium High-Quality Data
**Question**




- **Speaker:** Audience Member

- **Start:** [00:22:02](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1322s)

- **End:** [00:22:20](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1340s)

- **Question:** How do you differentiate between small high-quality data and medium high-quality data from a code training perspective?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:22:21](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1341s)

- **End:** [00:23:28](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1408s)

- **Addresses:** Defining data quality

- **Answer:** Data quality is categorized by using open-source datasets and filtering processes. Datasets like Neotron SFT, which are diverse and not heavily filtered, are considered lower quality compared to highly filtered ones like Open Thoughts. Quality can also be defined by complexity, such as the difficulty of questions, length, or pre-existing difficulty labels.



**Answer status:** Fully answered



2. Methodology for Reasoning Data
**Question**




- **Speaker:** Audience Member

- **Start:** [00:23:32](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1412s)

- **End:** [00:24:03](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1443s)

- **Question:** Is there a methodology for deciding what qualifies as reasoning data? Is this notion of reasoning domain-independent, or does it vary like legal versus mathematical reasoning?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:24:04](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1444s)

- **End:** [00:25:03](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1503s)

- **Addresses:** Reasoning data criteria and domain specificity

- **Answer:** The definition follows community standards where data typically consists of questions, long reasoning traces, and a final solution, with Math Olympiad problems being a prime example. The current data focuses on STEM, math, and code, relevant to benchmarks like MMLU, rather than specific domains like law.



**Answer status:** Fully answered



3. Automation of Data Recipes
**Question**




- **Speaker:** Audience Member

- **Start:** [00:25:04](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1504s)

- **End:** [00:25:14](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1514s)

- **Question:** Do you use automated data mixtures or recipe optimization, or are these recipes handcrafted?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:25:15](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1515s)

- **End:** [00:25:32](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1532s)

- **Addresses:** Automation of data recipes

- **Answer:** It is a mixture of both; quality and epoch estimation are automated, but the actual construction of the final data mixture is not fully automated.



**Answer status:** Fully answered



4. Defining Epoch Estimation
**Question**




- **Speaker:** Audience Member

- **Start:** [00:25:33](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1533s)

- **End:** [00:25:41](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1541s)

- **Question:** By epoch estimation, do you mean the total token budget for each dataset, or how many repeats of a data source are used?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:25:42](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1542s)

- **End:** [00:25:57](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1557s)

- **Addresses:** Definition of epoch estimation

- **Answer:** It refers to estimating the maximum number of repeats (epochs) of a data source that can be viewed before reaching diminishing returns on downstream tasks.



**Answer status:** Fully answered



5. Estimating Epochs for Datasets
**Question**




- **Speaker:** Audience Member

- **Start:** [00:25:58](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1558s)

- **End:** [00:26:00](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1560s)

- **Question:** How do you estimate that?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:26:01](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1561s)

- **End:** [00:27:01](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1621s)

- **Addresses:** Methodology for epoch estimation

- **Answer:** An ablation study is used where the number of repeats for a domain category is incrementally increased (from one repeat to two, four, etc.) while reallocating weights from lower-quality sources to observe the impact on downstream performance.



**Answer status:** Fully answered



6. Diversity vs. Quality First
**Question**




- **Speaker:** Audience Member

- **Start:** [00:27:09](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1629s)

- **End:** [00:27:43](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1663s)

- **Question:** Have you tried the opposite approach of quality first and diversity afterwards to see if that works better?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:27:44](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1664s)

- **End:** [00:28:05](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=1685s)

- **Addresses:** Comparison of curriculum order (diversity vs quality)

- **Answer:** Yes, they performed an ablation where they swapped the order, and it did not yield as good results as focusing on diversity first.



**Answer status:** Fully answered



7. Similarities to GRPO
**Question**




- **Speaker:** Audience Member

- **Start:** [00:49:20](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2960s)

- **End:** [00:49:50](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2990s)

- **Question:** Given that GRPO is a popular post-training framework, are there any similarities or contrasts to your RLP technique regarding advantage calculation and reward?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:49:51](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=2991s)

- **End:** [00:50:23](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3023s)

- **Addresses:** Relationship between RLP and GRPO

- **Answer:** The GRPO framework itself is used, but the method of calculating the reward is changed to an information-gain-based reward. The advantage calculation remains similar to standard GRPO usage.



**Answer status:** Fully answered



8. Vision-Language Alignment
**Question**




- **Speaker:** Audience Member

- **Start:** [00:50:25](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3025s)

- **End:** [00:50:33](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3033s)

- **Question:** Have you tried RLP or the other techniques on vision-language alignment?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:50:34](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3034s)

- **End:** [00:50:37](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3037s)

- **Addresses:** Applicability to vision-language models

- **Answer:** No, not yet.



**Answer status:** Fully answered



9. Future of RLHF Bias
**Question**




- **Speaker:** Audience Member

- **Start:** [00:50:46](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3046s)

- **End:** [01:52:15](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=6735s)

- **Question:** Is RLHF still a preferred way of using LLMs given the bias introduced by making humans feel better? Can we reduce hallucination or bias to prioritize disclosing information over pleasing humans?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:52:16](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3136s)

- **End:** [00:53:50](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3230s)

- **Addresses:** RLHF and future bias mitigation

- **Answer:** Ongoing work exists to build better safety classifiers, though it remains a challenge to keep them updated against adversarial data. While RLHF is still part of post-training, it has become a much smaller component. Newer methods like RLAIF (AI Feedback) might eventually help by using AI instead of human feedback to reduce subjectivity and bias.



**Answer status:** Fully answered



10. Quantifying General Web Crawl Quality
**Question**




- **Speaker:** Audience Member

- **Start:** [00:54:50](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3290s)

- **End:** [00:55:08](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3308s)

- **Question:** Could you speak more on how you quantify quality in general bodies of data like web crawl?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:55:09](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3309s)

- **End:** [00:55:29](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3329s)

- **Addresses:** Quantifying quality in non-specialized data

- **Answer:** FineWeb-edu classification is the most popular and basic approach used, which scores documents on an educational scale of 1 to 5. Other classifications, such as those categorizing domain (science, math) or academic level, can be performed using LLM-based classifiers on specific rubrics.



**Answer status:** Fully answered



11. Prefix/Token Selection for RLP
**Question**




- **Speaker:** Audience Member

- **Start:** [00:55:35](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3335s)

- **End:** [00:55:45](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3345s)

- **Question:** When doing RLP, how do you choose your prefixes? Do you use specific tokens or choose uniformly, and do you use the highest quality data?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:55:46](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3346s)

- **End:** [00:56:40](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3400s)

- **Addresses:** RLP implementation specifics (token selection and data source)

- **Answer:** In practice, they randomly choose a token in a document without fancy techniques, backprop the reward, and then use a new document. Furthermore, RLP is not restricted to high-quality data; it is performed on the general pre-training mixture, including web crawl data.



**Answer status:** Fully answered



12. Lower Bound of RLP Training
**Question**




- **Speaker:** Online Question

- **Start:** [00:56:41](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3401s)

- **End:** [00:56:58](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3418s)

- **Question:** How far back in the training (pre-training progress) can you go in RLP experiments and still beat the standard CPT baseline?



**Answer**


**Response segment 1**




- **Speaker:** Shrimai Prabhumoye (Presenter)

- **Start:** [00:56:59](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3419s)

- **End:** [00:57:30](https://www.youtube.com/watch?v=e_H_tkpCAK4&t=3450s)

- **Addresses:** Minimal data requirements for RLP efficacy

- **Answer:** Experiments were performed applying RLP on a 4 trillion token checkpoint (20% of the total 20 trillion token pre-training run), and gains compared to the baseline were still observed.



**Answer status:** Fully answered