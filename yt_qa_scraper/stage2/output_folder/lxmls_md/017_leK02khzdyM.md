Questions and Answers During the Video
1. Valid adjustment sets for intervention
**Question**




- **Speaker:** Jonas Peters

- **Start:** [00:04:21](https://www.youtube.com/watch?v=leK02khzdyM&t=261s)

- **End:** [00:04:24](https://www.youtube.com/watch?v=leK02khzdyM&t=264s)

- **Question:** If I just include 'A', should this also work, so we are not including 'C'?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Peters

- **Start:** [00:04:24](https://www.youtube.com/watch?v=leK02khzdyM&t=264s)

- **End:** [00:04:38](https://www.youtube.com/watch?v=leK02khzdyM&t=278s)

- **Addresses:** 1

- **Answer:** Yes, it should work. By removing 'C', you get a result close to the expected value of two, although it will be slightly different due to statistical variability.



**Answer status:** Fully answered



2. Invariance and causality
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:33:46](https://www.youtube.com/watch?v=leK02khzdyM&t=2026s)

- **End:** [00:34:24](https://www.youtube.com/watch?v=leK02khzdyM&t=2064s)

- **Question:** Given two datasets (one without intervention, one with some interventions), is there any way to guess which interventions would be most effective?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Peters

- **Start:** [00:34:24](https://www.youtube.com/watch?v=leK02khzdyM&t=2064s)

- **End:** [00:35:44](https://www.youtube.com/watch?v=leK02khzdyM&t=2144s)

- **Addresses:** 2

- **Answer:** So far, we are ignorant about modeling the interventions. It is a very interesting research question, and colleagues have looked into designing helpful environments, but there is no full answer yet regarding which intervention is most effective.



**Answer status:** Partially answered



3. Non-linear relationships
**Question**




- **Speaker:** Elena (Audience member)

- **Start:** [00:35:58](https://www.youtube.com/watch?v=leK02khzdyM&t=2158s)

- **End:** [00:36:13](https://www.youtube.com/watch?v=leK02khzdyM&t=2173s)

- **Question:** Can we consider non-linear relationships such as 𝑌=𝑋2 as well as non-Gaussian distributions?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Peters

- **Start:** [00:36:13](https://www.youtube.com/watch?v=leK02khzdyM&t=2173s)

- **End:** [00:36:40](https://www.youtube.com/watch?v=leK02khzdyM&t=2200s)

- **Addresses:** 3

- **Answer:** Yes, you can look at non-linear models as well, though the linear setting is often preferred because it allows summarizing the interventional distribution with a single number.



**Answer status:** Fully answered



4. Multiple testing and causal discovery
**Question**




- **Speaker:** Ivan (Audience member)

- **Start:** [00:38:03](https://www.youtube.com/watch?v=leK02khzdyM&t=2283s)

- **End:** [00:38:24](https://www.youtube.com/watch?v=leK02khzdyM&t=2304s)

- **Question:** Are there chances that if you look for too many variables, you have high chances of finding causality for things which are not causal? How can we manage this?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Peters

- **Start:** [00:38:24](https://www.youtube.com/watch?v=leK02khzdyM&t=2304s)

- **End:** [00:40:13](https://www.youtube.com/watch?v=leK02khzdyM&t=2413s)

- **Addresses:** 4

- **Answer:** You can screen variables down. Additionally, the method does not run into standard multiple testing problems because the validity of the output relies only on the true set of causal parents, providing a conservative guarantee.



**Answer status:** Fully answered



5. Coverage and hidden variables
**Question**




- **Speaker:** Zita (Audience member)

- **Start:** [00:40:46](https://www.youtube.com/watch?v=leK02khzdyM&t=2446s)

- **End:** [00:41:15](https://www.youtube.com/watch?v=leK02khzdyM&t=2475s)

- **Question:** Can you reason about the coverage of the causal variables, specifically how much you have covered if you cannot test all of them or don't know the full variable set?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Peters

- **Start:** [00:41:41](https://www.youtube.com/watch?v=leK02khzdyM&t=2501s)

- **End:** [00:43:01](https://www.youtube.com/watch?v=leK02khzdyM&t=2581s)

- **Addresses:** 5

- **Answer:** If hidden variables do not directly influence the target variable, they don't matter and coverage holds. When they do influence the target, we have made first steps, but a general algorithm for hidden variable causal discovery remains an open research question.



**Answer status:** Partially answered



6. Conditioning vs. Intervening
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:43:16](https://www.youtube.com/watch?v=leK02khzdyM&t=2596s)

- **End:** [00:43:32](https://www.youtube.com/watch?v=leK02khzdyM&t=2612s)

- **Question:** Can you explain again the difference between 𝑃(𝑌|𝑋) and 𝑃(𝑌|𝑑𝑜(𝑋))?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Peters

- **Start:** [00:43:35](https://www.youtube.com/watch?v=leK02khzdyM&t=2615s)

- **End:** [00:45:27](https://www.youtube.com/watch?v=leK02khzdyM&t=2727s)

- **Addresses:** 6

- **Answer:** Conditioning (𝑃(𝑌|𝑋)) tells you about the value of 𝑋 based on observing 𝑌, whereas intervening (𝑃(𝑌|𝑑𝑜(𝑋))) is a hard constraint that changes the system, meaning the distribution of 𝑋 does not change even when 𝑌 is fixed.



**Answer status:** Fully answered