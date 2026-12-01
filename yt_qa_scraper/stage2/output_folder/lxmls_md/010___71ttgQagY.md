Questions and Answers During the Video
1. Hyperparameter Tuning Methodology
**Question**




- **Speaker:** Audience member

- **Start:** [0:15:40](https://www.youtube.com/watch?v=__71ttgQagY&t=940s)

- **End:** [0:15:44](https://www.youtube.com/watch?v=__71ttgQagY&t=944s)

- **Question:** So what do you do? Multiple grid search? Bayesian search?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [0:15:44](https://www.youtube.com/watch?v=__71ttgQagY&t=944s)

- **End:** [0:16:07](https://www.youtube.com/watch?v=__71ttgQagY&t=967s)

- **Addresses:** The methodology for hyperparameter tuning.

- **Answer:** They used random search because it was difficult to apply Bayesian optimization given the discrete nature of many hyperparameters across different algorithms. Random search with a sufficient number of trials was effective and showed rapid saturation.



**Answer status:** Fully answered



2. Deciding the Search Space
**Question**




- **Speaker:** Audience member

- **Start:** [0:16:07](https://www.youtube.com/watch?v=__71ttgQagY&t=967s)

- **End:** [0:16:09](https://www.youtube.com/watch?v=__71ttgQagY&t=969s)

- **Question:** How did it decide the search space?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [0:16:09](https://www.youtube.com/watch?v=__71ttgQagY&t=969s)

- **End:** [0:16:25](https://www.youtube.com/watch?v=__71ttgQagY&t=985s)

- **Addresses:** How the hyperparameter search space was determined.

- **Answer:** The search space was defined by the algorithms themselves. Since each algorithm came with its own set of hyperparameters, they tuned everything for each algorithm, including cases with up to 20 hyperparameters.



**Answer status:** Fully answered



3. Definition of Unlearning
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [0:16:38](https://www.youtube.com/watch?v=__71ttgQagY&t=998s)

- **End:** [0:16:40](https://www.youtube.com/watch?v=__71ttgQagY&t=1000s)

- **Question:** Does anyone know what unlearning is by the way?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [0:16:40](https://www.youtube.com/watch?v=__71ttgQagY&t=1000s)

- **End:** [0:16:45](https://www.youtube.com/watch?v=__71ttgQagY&t=1005s)

- **Addresses:** Definition of unlearning.

- **Answer:** The speaker notes that nobody seems to know or everyone has a different idea because various groups have started to define it differently.



**Answer status:** Partially answered (acknowledges lack of consensus)



4. Scaling Laws and Sublinear Attention
**Question**




- **Speaker:** Audience member

- **Start:** [0:54:20](https://www.youtube.com/watch?v=__71ttgQagY&t=3260s)

- **End:** [0:55:18](https://www.youtube.com/watch?v=__71ttgQagY&t=3318s)

- **Question:** I have two questions. First, as a reviewer for empirical conferences, how should I approach reviewing benchmark-heavy papers? Second, why did Anthropic avoid sublinear attention approximations (like Linformer/Performer) in favor of quadratic variants despite performance metrics?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [0:55:44](https://www.youtube.com/watch?v=__71ttgQagY&t=3344s)

- **End:** [0:57:26](https://www.youtube.com/watch?v=__71ttgQagY&t=3446s)

- **Addresses:** How to review benchmark papers and the reasoning for Anthropic's scaling choices.

- **Answer:** Reviewers have an obligation to check the correctness of a submission; significance or novelty are secondary. Regarding the second question, models must scale to the billion-parameter level to be productionized; approximations that perform better on small benchmarks may not scale effectively in practice.



**Answer status:** Fully answered



5. Clarification on Magnus Scaling Study
**Question**




- **Speaker:** Audience member

- **Start:** [0:58:43](https://www.youtube.com/watch?v=__71ttgQagY&t=3523s)

- **End:** [0:59:05](https://www.youtube.com/watch?v=__71ttgQagY&t=3545s)

- **Question:** I want to ask about this Magnus paper. I remember the finding was negative about scaling laws, suggesting a low-cost test gives similar information. Do you have a gripe with us, or did you lump us in with the other scaling laws stuff?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [0:59:05](https://www.youtube.com/watch?v=__71ttgQagY&t=3545s)

- **End:** [0:59:59](https://www.youtube.com/watch?v=__71ttgQagY&t=3599s)

- **Addresses:** The speaker's opinion on the Magnus study.

- **Answer:** There is no gripe. The study was useful because it allowed for a meta-analysis regarding task-to-task transfer, highlighting that conclusions are often difficult to draw because researchers look at only small slices of reality. The overlap in the studies actually helped demonstrate these findings.



**Answer status:** Fully answered



6. Information Retrieval (IR) Evaluation
**Question**




- **Speaker:** Audience member

- **Start:** [1:00:03](https://www.youtube.com/watch?v=__71ttgQagY&t=3603s)

- **End:** [1:00:16](https://www.youtube.com/watch?v=__71ttgQagY&t=3616s)

- **Question:** Can you explain the information retrieval-based evaluation you used? Why did you use it and how?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [1:00:16](https://www.youtube.com/watch?v=__71ttgQagY&t=3616s)

- **End:** [1:01:22](https://www.youtube.com/watch?v=__71ttgQagY&t=3682s)

- **Addresses:** Usage and implementation of IR-based evaluation.

- **Answer:** They used a QA-based evaluation. IR-based evaluation is good for general tasks, but for specific domains like clinical notes, they used a language model to automatically generate clinically relevant multiple-choice questions from references and compared how well different systems answered them, looking at the agreement rate.



**Answer status:** Fully answered



7. Scientific Approach vs. Tinkering
**Question**




- **Speaker:** Audience member

- **Start:** [1:01:25](https://www.youtube.com/watch?v=__71ttgQagY&t=3685s)

- **End:** [1:02:18](https://www.youtube.com/watch?v=__71ttgQagY&t=3738s)

- **Question:** Is the debate between scientific approaches (hypothesis-driven) and tinkering part of the problem, and how do we solve it? Also, given resource costs, how can we make the scientific approach more feasible?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [1:02:20](https://www.youtube.com/watch?v=__71ttgQagY&t=3740s)

- **End:** [1:05:07](https://www.youtube.com/watch?v=__71ttgQagY&t=3907s)

- **Addresses:** The tradeoff between tinkering and scientific rigor, and managing resource costs.

- **Answer:** Tinkering is fine, but leaderboard chasing with many hypotheses reduces statistical power and confidence. We need informed tinkering based on a small number of reasonable hypotheses. Concerning resource costs, the speaker is optimistic that future progress will eventually make the high resource needs of current methods obsolete.



**Answer status:** Fully answered



8. Reliability of Automated Metrics
**Question**




- **Speaker:** Audience member

- **Start:** [1:05:26](https://www.youtube.com/watch?v=__71ttgQagY&t=3926s)

- **End:** [1:06:05](https://www.youtube.com/watch?v=__71ttgQagY&t=3965s)

- **Question:** Is using Spearman correlation to validate metrics reliable, or are there other approaches to ensure we can trust them?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [1:06:12](https://www.youtube.com/watch?v=__71ttgQagY&t=3972s)

- **End:** [1:07:40](https://www.youtube.com/watch?v=__71ttgQagY&t=4060s)

- **Addresses:** The reliability of metric validation.

- **Answer:** Reference-based evaluation requires trust in the reference quality. In domains like radiology, notes are written and verified by experts, providing a reliable baseline. Eventually, reference-free metrics would be ideal, but determining the utility function for such metrics is difficult, especially in complex fields like healthcare.



**Answer status:** Fully answered



9. Measuring Completeness in Evaluation
**Question**




- **Speaker:** Audience member

- **Start:** [1:07:45](https://www.youtube.com/watch?v=__71ttgQagY&t=4065s)

- **End:** [1:08:21](https://www.youtube.com/watch?v=__71ttgQagY&t=4101s)

- **Question:** How do you measure the completeness of covering the entire task, and how do you apply or transfer that assessment to other subdomains?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [1:08:22](https://www.youtube.com/watch?v=__71ttgQagY&t=4102s)

- **End:** [1:10:02](https://www.youtube.com/watch?v=__71ttgQagY&t=4202s)

- **Addresses:** Measuring task completeness and domain transfer.

- **Answer:** The gap in assessment completeness often exists because language models struggle with rare abnormalities. While they use context engineering, the models perform best on frequent findings. To improve, we should use better-aligned or domain-specific language models rather than general-purpose ones.



**Answer status:** Fully answered



10. Confidence in New Fields and Metrics
**Question**




- **Speaker:** Audience member

- **Start:** [1:10:12](https://www.youtube.com/watch?v=__71ttgQagY&t=4212s)

- **End:** [1:10:49](https://www.youtube.com/watch?v=__71ttgQagY&t=4249s)

- **Question:** Do you have intuition on the best way to know when we have a good metric in new fields like unlearning or interpretability?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [1:10:58](https://www.youtube.com/watch?v=__71ttgQagY&t=4258s)

- **End:** [1:12:18](https://www.youtube.com/watch?v=__71ttgQagY&t=4338s)

- **Addresses:** Determining metric validity in new fields.

- **Answer:** Being less confident in proxy metrics is usually correct. Validating against human experts periodically, similar to how the CASP competition works in protein folding, is necessary. There is no silver bullet; one must do both automated and human-expert evaluation.



**Answer status:** Fully answered



11. Subjectivity and LLM as Judge
**Question**




- **Speaker:** Audience member

- **Start:** [1:12:38](https://www.youtube.com/watch?v=__71ttgQagY&t=4358s)

- **End:** [1:13:32](https://www.youtube.com/watch?v=__71ttgQagY&t=4412s)

- **Question:** Given that many tasks are subjective and LLMs themselves may be trained on flawed metrics, how do we mitigate subjectivity and the potential for propagating issues when using LLMs as judges?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [1:13:44](https://www.youtube.com/watch?v=__71ttgQagY&t=4424s)

- **End:** [1:15:37](https://www.youtube.com/watch?v=__71ttgQagY&t=4537s)

- **Addresses:** Mitigating issues with LLMs as judges.

- **Answer:** LLM-as-a-judge is a useful but brittle paradigm. Its performance depends on prompt engineering and context. To use it reliably, one must thoroughly characterize how the model behaves and ensure that the evaluation isn't too brittle to the choice of prompts or examples. Transparency in the evaluation process is essential.



**Answer status:** Fully answered