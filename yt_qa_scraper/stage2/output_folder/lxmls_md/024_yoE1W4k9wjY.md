Questions and Answers During the Video
1. Is scale all we need?
**Question**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:01:30](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=90s)

- **End:** [00:01:42](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=102s)

- **Question:** Is scale all we need for training language models?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:03:22](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=202s)

- **End:** [00:03:39](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=219s)

- **Addresses:** 1

- **Answer:** Scaling infrastructure and training bigger, deeper, wider models is one possible answer and provides significant gains, but it is not necessarily all that is needed.



**Answer status:** Partially answered



2. What do we do when something goes wrong with a large model?
**Question**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:08:06](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=486s)

- **End:** [00:08:27](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=507s)

- **Question:** What should be done when a large language model makes a mistake, given that retraining is expensive and it acts as a black box?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:08:32](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=512s)

- **End:** [00:09:09](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=549s)

- **Addresses:** 2

- **Answer:** We should explore how to look inside the model, add structure so predictions can be understood, and enable control over the inner workings through memory, attribution, controllable generation, and tool use.



**Answer status:** Fully answered



3. Why do we need memory in language models?
**Question**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:09:26](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=566s)

- **End:** [00:09:29](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=569s)

- **Question:** Why do we need to endow models with a form of memory?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:09:32](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=572s)

- **End:** [00:09:52](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=592s)

- **Addresses:** 3

- **Answer:** Memory could improve performance, potentially increase efficiency, and help with the controllability and updatability of the model.



**Answer status:** Fully answered



4. What is the metric used for open QA?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [00:49:54](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=2994s)

- **End:** [00:49:59](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=2999s)

- **Question:** What is the numeric metric used for open question answering?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:50:16](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3016s)

- **End:** [00:50:59](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3059s)

- **Addresses:** 4

- **Answer:** For short answers, they use simple string matching, allowing for answers from different passages if the content matches.



**Answer status:** Fully answered



5. Is only true information passed to the network?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [00:51:22](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3082s)

- **End:** [00:51:29](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3089s)

- **Question:** Do you have any rule for accepting or rejecting new information, or is only true information passed to the network?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:51:32](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3092s)

- **End:** [00:53:18](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3198s)

- **Addresses:** 5

- **Answer:** We generally don't know what true information is, as facts are often debatable or contradictory. Instead of finding ground truth, a better approach is to ingest information and attribute it to its source, allowing the user to decide what is trustworthy.



**Answer status:** Fully answered



6. How does the model work on numbers?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [00:53:23](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3203s)

- **End:** [00:53:26](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3206s)

- **Question:** How does the model work on numbers?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:53:30](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3210s)

- **End:** [00:54:09](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3249s)

- **Addresses:** 6

- **Answer:** Nothing special is done; it just processes the strings that represent numbers. This is why feeding strings into a model is not the right way to achieve numerical reasoning; models should be given ways to actually reason with numbers or be endowed with tools like calculators.



**Answer status:** Fully answered



7. How are new entity embeddings initialized?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [00:54:10](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3250s)

- **End:** [00:54:21](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3261s)

- **Question:** For the FILM approach, when a new entity is added to the fact memory, is its embedding initialized randomly or can initialization be informed by related known entities?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:54:25](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3265s)

- **End:** [00:56:07](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3367s)

- **Addresses:** 7

- **Answer:** The FILM memory is compositional, so you can compute representations for known entities and relations. If it's a completely new entity or relation, it might not work, but I am not certain about the specific implementation details and defer to the paper authors.



**Answer status:** Uncertain



8. What data augmentation can increase fairness?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [00:56:32](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3392s)

- **End:** [00:56:52](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3412s)

- **Question:** What kind of data augmentation can we do to increase fairness, such as randomly replacing gendered pronouns?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [00:56:53](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3413s)

- **End:** [01:00:19](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3619s)

- **Addresses:** 8

- **Answer:** Data augmentation is complex because balancing one dimension might introduce biases in another. Scrubbing pronouns can create a sense of false progress, as biases exist in subtler ways, like the choice of adjectives. We should try to develop techniques that deal with imbalanced data rather than just scrubbing high-level markers.



**Answer status:** Fully answered



9. What are open questions in constraint generation?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [01:00:22](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3622s)

- **End:** [01:00:34](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3634s)

- **Question:** What are some open questions in constraint generation or control knob settings?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [01:00:36](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3636s)

- **End:** [01:02:35](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3755s)

- **Addresses:** 9

- **Answer:** You can put constraints on the input side (e.g., using structured sources) or on the output side (e.g., controlling for style, dialect, verbosity/length, or user-specific context).



**Answer status:** Fully answered



10. How is controllable policy better than training on fair data?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [01:02:40](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3760s)

- **End:** [01:03:00](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3780s)

- **Question:** Could you speak more to how providing controllable policies for a model is a better approach than trying to train on clean or fair data, considering that only a select number of people might be able to control them?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [01:04:14](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3854s)

- **End:** [01:06:06](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3966s)

- **Addresses:** 10

- **Answer:** We cannot pretend differences don't exist; we should not discriminate based on them. I agree that having a small number of people set policies is suboptimal, and we need to work as computer scientists and society members to advocate for better processes.



**Answer status:** Fully answered



11. Can these approaches be used for other languages?
**Question**




- **Speaker:** Monitor (Questioner)

- **Start:** [01:06:23](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3983s)

- **End:** [01:06:34](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3994s)

- **Question:** What do you think about whether the approaches explained can be used for other languages, as English is more stable for current research?



**Answer**


**Response segment 1**




- **Speaker:** Slav Petrov (Presenter)

- **Start:** [01:06:39](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=3999s)

- **End:** [01:08:29](https://www.youtube.com/watch?v=yoE1W4k9wjY&t=4109s)

- **Addresses:** 11

- **Answer:** The approaches should work for other languages, but we spend too much effort on English. We should move toward more language-agnostic or tokenization-free approaches that embrace the variety of languages.



**Answer status:** Fully answered