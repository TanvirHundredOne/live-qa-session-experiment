Questions and Answers During the Video
1. How does Direct Preference Optimization (DPO) work?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:03:57](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=237s)

- **End:** [00:04:12](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=252s)

- **Question:** Given query 𝑋 and pairs of responses (positive 𝑌 and negative 𝑌′), what is the right way to train this model?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:04:39](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=279s)

- **End:** [00:05:51](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=351s)

- **Addresses:** 1

- **Answer:** DPO (Direct Preference Optimization) is a method to fine-tune large-scale language models using binary preference data. The loss function is designed such that it decreases if the probability assigned to the desirable response increases, and the probability assigned to the undesirable response decreases.



**Answer status:** Fully answered



2. Why use a reference model?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:06:33](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=393s)

- **End:** [00:06:44](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=404s)

- **Question:** What is the role of the reference model (𝑃0)?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:06:45](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=405s)

- **End:** [00:07:04](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=424s)

- **Addresses:** 2

- **Answer:** The reference model represents our prior belief over the answer distribution, acting as a constant term that regularizes learning.



**Answer status:** Fully answered



3. Why learn if the reference model is correct?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:10:44](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=644s)

- **End:** [00:11:13](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=673s)

- **Question:** If the reference model is already correct, why would I actually learn it, especially if I initialize the model (𝑃𝜃) with 𝑃0?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:12:44](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=764s)

- **End:** [00:13:20](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=800s)

- **Addresses:** 3

- **Answer:** This dilemma suggests a missing degree of freedom: a balance between our trust in the prior (reference model) and the data. The original DPO lacked a way to control this trade-off, which necessitated the introduction of a new hyperparameter.



**Answer status:** Fully answered



4. How does the 'gamma' parameter affect DPO?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:14:52](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=892s)

- **End:** [00:14:56](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=896s)

- **Question:** What happens with the extra hyperparameter 'gamma' that we introduced?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:14:57](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=897s)

- **End:** [00:16:33](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=993s)

- **Addresses:** 4

- **Answer:** Gamma controls the trade-off. When gamma is very large, the model keeps the ordering as it is (no learning). When gamma is close to zero, it ignores the reference model and focuses solely on the preference data (fitting a Bernoulli distribution).



**Answer status:** Fully answered



5. Why does early stopping help DPO?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:23:06](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1386s)

- **End:** [00:23:37](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1417s)

- **Question:** How did DPO work empirically given the theoretical issues regarding model initialization and training?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:23:38](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1418s)

- **End:** [00:25:01](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1501s)

- **Addresses:** 5

- **Answer:** Training the model as little as possible acts as an implicit regularization because gradient descent has an implicit bias toward finding lower-norm solutions. Stopping early keeps the model near its initialization, preventing it from deviating too far where the quality might degrade.



**Answer status:** Fully answered



6. How do we make DPO more effective?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:30:28](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1828s)

- **End:** [00:30:48](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1848s)

- **Question:** If the issue with DPO is that it is off-policy, how can we improve it?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:30:49](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1849s)

- **End:** [00:31:02](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=1862s)

- **Addresses:** 6

- **Answer:** The solution is to create an on-policy or "proper" DPO version by sampling responses directly from the current model (𝑃𝜃) rather than the reference model (𝑃0).



**Answer status:** Fully answered



7. How does DPO compare to PPO + Reward Model?
**Question**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:39:46](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2386s)

- **End:** [00:40:02](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2402s)

- **Question:** Why would anyone use DPO when we know PPO with a learned reward model is better?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:40:03](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2403s)

- **End:** [00:42:03](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2523s)

- **Addresses:** 7

- **Answer:** The offline nature of DPO exists in the same way for PPO with a learned reward model. Since both approaches use similar loss functions and optimization techniques, there is not necessarily a major structural advantage to one over the other in that regard, though reward models might sometimes generalize better.



**Answer status:** Fully answered



8. Is DPO overhyped?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:42:47](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2567s)

- **End:** [00:43:35](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2615s)

- **Question:** Have we overestimated DPO, and is it really the way to go, or is it just an artifact of our publication speed?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:43:36](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2616s)

- **End:** [00:45:17](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2717s)

- **Addresses:** 8

- **Answer:** Preference-based learning is a fundamentally good idea. While DPO ignited interest in this area, it is likely not the definitive formula everyone needs to use forever. It is a stepping stone for preference-based or ranking-based learning.



**Answer status:** Fully answered



9. Defining ranking accuracy and win rate
**Question**




- **Speaker:** Audience Member

- **Start:** [00:47:03](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2823s)

- **End:** [00:47:12](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2832s)

- **Question:** Can you define ranking accuracy and win rate?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:47:13](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2833s)

- **End:** [00:48:22](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2902s)

- **Addresses:** 9

- **Answer:** Ranking accuracy is the proportion of examples where the model assigns higher probability to the desirable answer over the undesirable one. Win rate is the ratio comparing the performance of the current model's output versus the reference model's output, often judged by a proxy like GPT-4.



**Answer status:** Fully answered



10. How does 'gamma' differ from other regularizers?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:48:25](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2905s)

- **End:** [00:48:42](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2922s)

- **Question:** Regarding the 'gamma' introduced in the first work and the NLL (negative log-likelihood) regularizer in the second, do you have any hypothesis on how they work similarly or differently?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:48:43](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=2923s)

- **End:** [00:50:11](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3011s)

- **Addresses:** 10

- **Answer:** In an offline/off-policy DPO setup, gamma is necessary to keep the model within the neighborhood of the initialization. In an on-policy setup, such regularization is likely unnecessary because the ranking is already being aligned with the current model's outputs.



**Answer status:** Fully answered



11. Is GPT-4 a reliable judge?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:50:14](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3014s)

- **End:** [00:50:35](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3035s)

- **Question:** Do you think GPT-4 is reliable as a judge? Where does this perceived notion of reliability come from?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:50:36](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3036s)

- **End:** [00:52:13](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3133s)

- **Addresses:** 11

- **Answer:** It is not perfectly reliable, but it acts as a low-variance estimator compared to human annotators. It cannot do anything beyond the data it was trained on, but it correlates well with human judgment on average for some problems.



**Answer status:** Fully answered



12. Could we do this at decoding time?
**Question**




- **Speaker:** Andre Martin (Online Participant)

- **Start:** [00:55:25](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3325s)

- **End:** [00:56:17](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3377s)

- **Question:** What are the possibilities for performing preference alignment at decoding time, rather than during fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Kyunghyun Cho (Presenter)

- **Start:** [00:56:18](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3378s)

- **End:** [00:58:44](https://www.youtube.com/watch?v=YMyO_S-O6yQ&t=3524s)

- **Addresses:** 12

- **Answer:** Performing alignment at decoding time is a viable alternative to fine-tuning, but training allows the inclusion of extra information during the optimization process that might make the model more generalizable. Both approaches have trade-offs regarding speed, variance, and the ability to incorporate frequent feedback.



**Answer status:** Fully answered