Questions and Answers During the Video
1. What is the right way to train this model?
**Question**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:03:56](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=236s)

- **End:** [00:04:11](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=251s)

- **Question:** Given this kind of trick that we have that is query X, and then positive response y, and negative response y prime, what is right way to train this model?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:04:14](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=254s)

- **End:** [00:04:46](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=286s)

- **Addresses:** 1

- **Answer:** The speaker describes historical methods including Reinforcement Learning from Human Feedback (RLHF), which involved fitting a reward function and using PPO, and the more recent Direct Preference Optimization (DPO).



**Answer status:** Fully answered



2. Is DPO really better than PPO plus the learned reward function?
**Question**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:05:56](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=356s)

- **End:** [00:05:58](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=358s)

- **Question:** Is this really better than using PPO plus the learned reward function?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:05:58](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=358s)

- **End:** [00:06:07](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=367s)

- **Addresses:** 2

- **Answer:** The speaker states there is a debate with mixed outcomes, but notes it is widely used.



**Answer status:** Partially answered



3. What if the reference model is correct?
**Question**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:08:02](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=482s)

- **End:** [00:08:03](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=483s)

- **Question:** What if the reference model or the prior model P0 is correct?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:08:03](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=483s)

- **End:** [00:09:08](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=548s)

- **Addresses:** 3

- **Answer:** The speaker explains that if the reference model assigns higher probability to the desirable answer, it pushes the term to the left of the plot, resulting in a huge amount of learning on P-theta, essentially ensuring learning happens more on that pair.



**Answer status:** Fully answered



4. What happens if the reference model is incorrect?
**Question**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:09:37](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=577s)

- **End:** [00:09:40](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=580s)

- **Question:** What happens if the reference model is incorrect?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:09:40](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=580s)

- **End:** [00:10:24](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=624s)

- **Addresses:** 4

- **Answer:** The speaker explains that the learning signal becomes extremely small, converging towards zero at an exponential rate, meaning if the collected triplet disagrees with the prior belief, the model ignores it.



**Answer status:** Fully answered



5. Why would I actually learn it?
**Question**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:10:44](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=644s)

- **End:** [00:10:50](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=650s)

- **Question:** If my reference model is already correct, why would I actually learn it?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:10:54](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=654s)

- **End:** [00:12:39](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=759s)

- **Addresses:** 5

- **Answer:** The speaker explains that since P-theta is often initialized with P0, the terms effectively cancel out, resulting in no learning. This leads to the conclusion that a degree of freedom is missing.



**Answer status:** Fully answered



6. How did DPO work?
**Question**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:22:46](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1366s)

- **End:** [00:22:50](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1370s)

- **Question:** How did it work?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:22:50](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1370s)

- **End:** [00:24:59](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1499s)

- **Addresses:** 6

- **Answer:** The speaker suggests that one of the most important factors is to fine-tune as little as possible, noting that gradient-based optimization algorithms have an implicit bias toward solutions with a lower norm, effectively regularizing learning to stay near initialization.



**Answer status:** Fully answered



7. Is DPO really the way to go?
**Question**




- **Speaker:** Unknown speaker

- **Start:** [00:43:15](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2595s)

- **End:** [00:43:24](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2604s)

- **Question:** Is DPO really the way to go, or is it just an artifact of our publication speed?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:43:37](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2617s)

- **End:** [00:45:16](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2716s)

- **Addresses:** 7

- **Answer:** The speaker states that preference-based learning is generally a good idea, as ranking is what is cared about rather than exact scores. He suggests that while DPO ignited interest in this area, the specific formula used may not be the ultimate one.



**Answer status:** Partially answered



8. Is that like a sweet spot?
**Question**




- **Speaker:** Unknown speaker

- **Start:** [00:45:36](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2736s)

- **End:** [00:45:51](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2751s)

- **Question:** Is that bit where the win rate and ranking accuracy intersect like a sweet spot between the two?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:46:01](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2761s)

- **End:** [00:47:00](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2820s)

- **Addresses:** 8

- **Answer:** The speaker clarifies that it is a sweet spot if the goal were to balance those two metrics, but the true goal is to maximize generation quality using ranking as a proxy, which is a "lousy" proxy outside a limited region.



**Answer status:** Fully answered



9. What do you define by ranking accuracy and win rate?
**Question**




- **Speaker:** Unknown speaker

- **Start:** [00:47:03](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2823s)

- **End:** [00:47:11](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2831s)

- **Question:** What do you define by ranking accuracy and win rate?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:47:12](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2832s)

- **End:** [00:48:19](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2899s)

- **Addresses:** 9

- **Answer:** The speaker defines ranking accuracy as the proportion of examples where the model correctly orders the desirable response over the undesirable one, and win rate as the metric comparing responses from the reference model vs. current model, often using GPT-4 as a judge.



**Answer status:** Fully answered



10. Do you have any hypothesis on how they are working similarly or differently?
**Question**




- **Speaker:** Unknown speaker

- **Start:** [00:48:25](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2905s)

- **End:** [00:48:40](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2920s)

- **Question:** Regarding the gamma introduced in the first work and the NLL regularizer in the second one, do you have any hypothesis on how they are working similarly or differently?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:48:46](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2926s)

- **End:** [00:50:10](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3010s)

- **Addresses:** 10

- **Answer:** The speaker explains that in an off-policy setting, gamma is necessary because the ranking accuracy is only a good proxy in the neighborhood of initialization. In an on-policy setting, gamma is likely not needed if the ranking of responses probable under the current model is correct.



**Answer status:** Fully answered



11. Do you think that GPT-4 is reliable in this sense?
**Question**




- **Speaker:** Unknown speaker

- **Start:** [00:50:14](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3014s)

- **End:** [00:50:35](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3035s)

- **Question:** Do you think that GPT-4 is reliable in this sense, and where does this perceived notion of reliability come from?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:50:38](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3038s)

- **End:** [00:52:08](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3128s)

- **Addresses:** 11

- **Answer:** The speaker states GPT-4 is not perfectly reliable. He clarifies that "reliable" in this context means having lower variance than human annotators, not necessarily lower bias, noting it cannot perform beyond the data it was trained on.



**Answer status:** Fully answered



12. Do you have an insight into if we were to punish the other way around?
**Question**




- **Speaker:** Unknown speaker

- **Start:** [00:52:16](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3136s)

- **End:** [00:52:50](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3170s)

- **Question:** There is a counter-intuitivity in why DPO works in terms of wanting to penalize the wrong answer, so do you have an insight into if we were to punish the other way around, how would you go about it?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:53:05](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3185s)

- **End:** [00:55:14](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3314s)

- **Addresses:** 12

- **Answer:** The speaker notes it was only counterintuitive because the gamma was not introduced. With gamma, it is intuitive that if one has a strong belief in the prior, data points that disagree should be ignored. He suggests that online annotation is always a good idea if quality can be measured on the fly.



**Answer status:** Fully answered



13. What do you think could change if you could afford to do some of the work at decoding time?
**Question**




- **Speaker:** Andre Martin

- **Start:** [00:55:17](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3317s)

- **End:** [00:56:16](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3376s)

- **Question:** Given the off-policy issue mentioned, what do you think could change if you could afford to do some of the work at decoding time as opposed to doing all the work during fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho

- **Start:** [00:56:19](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3379s)

- **End:** [00:58:43](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3523s)

- **Addresses:** 13

- **Answer:** The speaker notes that while decoding-time solutions are appealing, training allows the inclusion of extra information to refine reward models that decoding cannot access. He suggests that if information can be collected during training time to better calibrate the model, fine-tuning might remain superior to pure decoding-time approaches.



**Answer status:** Fully answered