Questions and Answers During the Video
1. LLMs and Reasoning Capabilities
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:01:06](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=66s)

- **End:** [00:01:06](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=66s)

- **Question:** What is my answer for this question [regarding if LLMs can reason]?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:01:12](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=72s)

- **End:** [00:01:21](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=81s)

- **Addresses:** 1

- **Answer:** I don't know, because it really depends on the definition of reasoning.



**Answer status:** Fully answered



2. Supervised Fine-Tuning Generalization
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:19:07](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1147s)

- **End:** [00:19:10](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1150s)

- **Question:** If that [Supervised Fine-Tuning] can solve reasoning, my talk is done here; do we have to more [than collect examples]?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:19:07](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1147s)

- **End:** [00:19:10](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1150s)

- **Addresses:** 2

- **Answer:** It doesn't generalize well.



**Answer status:** Fully answered



3. Human vs Machine Training Data
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:26:00](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1560s)

- **End:** [00:26:08](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1568s)

- **Question:** Why generated from the model instead of from humans?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:26:25](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1585s)

- **End:** [00:26:47](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=1607s)

- **Addresses:** 3

- **Answer:** The response distribution is closer to what you want to train, making it easier to train the model.



**Answer status:** Fully answered



4. Non-Verifiable Tasks
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:37:42](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2262s)

- **End:** [00:37:45](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2265s)

- **Question:** Can anyone give examples of non-verifiable tasks?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:37:52](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2272s)

- **End:** [00:37:56](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2276s)

- **Addresses:** 4

- **Answer:** Creative writing.



**Answer status:** Fully answered



5. Decoding Issues in Reasoning Paradigms
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:40:08](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2408s)

- **End:** [00:40:24](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2424s)

- **Question:** Any decoding issue in the paradigm of generating reasoning tokens and then final answers?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:40:30](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2430s)

- **End:** [00:40:48](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2448s)

- **Addresses:** 5

- **Answer:** The model is just designed to predict the next token, and the challenge is how that creates a situation where the outcome is not aligned to the expected outcome.



**Answer status:** Fully answered



6. Self-Consistency for Direct Answers
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:48:02](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2882s)

- **End:** [00:48:26](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2906s)

- **Question:** When the LLM outputs a direct answer without intermediate steps, we use sample several times and then choose the most common answer; will you [do something else]?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:48:43](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2923s)

- **End:** [00:48:50](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2930s)

- **Addresses:** 6

- **Answer:** You can just get probabilities.



**Answer status:** Fully answered



7. Direct Response vs Sampling Multiple Times
**Question**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:49:27](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2967s)

- **End:** [00:49:40](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2980s)

- **Question:** Change self-consistency by letting LLMs generate multiple response instead of sampling multiple times and then choosing the most common answer; does this make sense?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:49:55](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=2995s)

- **End:** [00:50:17](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3017s)

- **Addresses:** 7

- **Answer:** Yes, you just need to choose the final answer with maximum probability, using the max marginal inference principle.



**Answer status:** Fully answered



8. Confidence as a Hallucination Indicator
**Question**




- **Speaker:** Audience Member

- **Start:** [00:59:16](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3556s)

- **End:** [00:59:18](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3558s)

- **Question:** Do you think this [average log probabilities of output token sequences] is a good indicator for hallucinations?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [00:59:19](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3559s)

- **End:** [00:59:34](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3574s)

- **Addresses:** 8

- **Answer:** Yes, from our empirical observation, we can see after the reasoning path, there's a huge jump on confidence for the final answer.



**Answer status:** Fully answered



9. Search Necessity
**Question**




- **Speaker:** Audience Member

- **Start:** [00:59:58](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3598s)

- **End:** [01:00:04](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3604s)

- **Question:** I just like to expand more on that [Richard Sutton's scaling learning and search] and why you believe that search is not as necessary.



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [01:00:06](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3606s)

- **End:** [01:01:12](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3672s)

- **Addresses:** 9

- **Answer:** When you build a model you don't have to keep search in mind, but after it's built you can use it as a tool; for reasoning research, I care about fundamental abilities, and while you can search everything, it depends if you want intelligence or just search.



**Answer status:** Fully answered



10. Sampling vs Logits in Distribution
**Question**




- **Speaker:** Audience Member

- **Start:** [01:01:21](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3681s)

- **End:** [01:01:44](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3704s)

- **Question:** Wouldn't sampling converge on a different distribution in the case where the most likely next token leads to a diffuse distribution for the following token... so wouldn't these two methods [sampling vs greedy/logits] fundamentally differ?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [01:01:46](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3706s)

- **End:** [01:02:10](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3730s)

- **Addresses:** 10

- **Answer:** We still don't know how the distribution is reshaped during the training stage; it's very hard to answer this question.



**Answer status:** Partially answered (Answered that it is unknown/hard to explain).



11. Reasoning vs Answer Extraction
**Question**




- **Speaker:** Audience Member

- **Start:** [01:02:16](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3736s)

- **End:** [01:02:37](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3757s)

- **Question:** How to differentiate reasoning and answer... what if the answer can be like a program then how to differentiate the reasoning and the answer?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [01:02:38](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3758s)

- **End:** [01:03:10](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3790s)

- **Addresses:** 11

- **Answer:** If the answer is a program it's harder to extract; for the general case, you have to write a very careful parser for the final answer.



**Answer status:** Fully answered



12. Challenges in Self-Consistency
**Question**




- **Speaker:** Audience Member

- **Start:** [01:03:13](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3793s)

- **End:** [01:03:26](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3806s)

- **Question:** What if the problem is very challenging so such that actually the lower confidence answer might be the correct answer... how can I use the self-consistency method?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [01:03:26](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3806s)

- **End:** [01:03:36](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3816s)

- **Addresses:** 12

- **Answer:** Self-consistency is done; it's not perfect.



**Answer status:** Fully answered



13. Future Job Security
**Question**




- **Speaker:** Audience Member

- **Start:** [01:03:37](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3817s)

- **End:** [01:03:58](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3838s)

- **Question:** Considering that conversations that AGI is coming... what skills do you develop in kids to give them a shot to survive in the future that is coming?



**Answer**


**Response segment 1**




- **Speaker:** Denny Zhou (Presenter)

- **Start:** [01:04:01](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3841s)

- **End:** [01:05:45](https://www.youtube.com/watch?v=ebnX5Ur1hBk&t=3945s)

- **Addresses:** 13

- **Answer:** I'm not quite sure, my answer is the most scary thing is I wouldn't come back and then I lost my job; I saw many restrictions, I don't know if anyone really needs those AI models just for fun, but they are a good assistant for coding.



**Answer status:** Fully answered