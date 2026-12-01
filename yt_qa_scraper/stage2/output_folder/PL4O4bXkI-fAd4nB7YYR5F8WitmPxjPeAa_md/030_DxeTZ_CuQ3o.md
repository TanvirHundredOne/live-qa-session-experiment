Questions and Answers During the Video
1. Justification for maximizing likelihood
**Question**




- **Speaker:** Audience member

- **Start:** [00:16:53](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1013s)

- **End:** [00:17:01](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1021s)

- **Question:** Why are we maximizing the likelihood?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:17:05](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1025s)

- **End:** [00:17:27](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1047s)

- **Addresses:** 1

- **Answer:** The presenter acknowledges the question and explains that the topic of *why* to maximize likelihood will be addressed later in the lecture, noting that he has only defined the mathematical model so far.



**Answer status:** Partially answered (Defers to later in the lecture).



2. Clarification on latent assignment variable notation
**Question**




- **Speaker:** Audience member

- **Start:** [00:17:53](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1073s)

- **End:** [00:18:13](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1093s)

- **Question:** Could you clarify the notation for the assignment variable 𝑧𝑛? You used 𝑧𝑛 from 1 to 𝐾 and then 𝑧𝑛𝑘 as 0 or 1.



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:18:13](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1093s)

- **End:** [00:19:06](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=1146s)

- **Addresses:** 2

- **Answer:** The presenter confirms that both refer to the same concept. He explains that 𝑧𝑛𝑘 is the one-hot encoded expansion of the assignment 𝑧𝑛, representing the assignment as a vector with a 1 at the position of the cluster 𝑘.



**Answer status:** Fully answered.



3. Symmetry in Gaussian Mixture Model optima
**Question**




- **Speaker:** Presenter

- **Start:** [00:42:14](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2534s)

- **End:** [00:43:13](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2593s)

- **Question:** If you have an optimum solution for 𝜋, 𝜇, and 𝜎, are there other equally good solutions, and what symmetry leads to them?



**Answer**


**Response segment 1**




- **Speaker:** Audience member

- **Start:** [00:43:15](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2595s)

- **End:** [00:43:30](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2610s)

- **Addresses:** 3

- **Answer:** Suggests switching the first and second clusters (means and sigmas).



**Response segment 2**




- **Speaker:** Presenter

- **Start:** [00:43:30](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2610s)

- **End:** [00:45:44](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2744s)

- **Addresses:** 3

- **Answer:** The presenter confirms the suggestion, noting that one can switch all parameters between two clusters (pi, sigma, and means) to reach another optimum. He generalizes this by stating that any permutation of the 𝐾 groups will result in an equally optimal objective value.



**Answer status:** Fully answered.



4. Conditions for non-identifiability
**Question**




- **Speaker:** Audience member

- **Start:** [00:45:57](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2757s)

- **End:** [00:46:00](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2760s)

- **Question:** What condition do you mean for non-identifiability?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:46:10](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2770s)

- **End:** [00:46:47](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=2807s)

- **Addresses:** 4

- **Answer:** The presenter explains that if additional information regarding which groups are which is provided, the number of symmetries might be reduced. He states that the previous discussion assumes distinct clusters, leading to at least 𝐾! permutations that yield the same optimal value.



**Answer status:** Fully answered.



5. Likelihood value behavior at boundaries
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:14](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3194s)

- **End:** [00:53:23](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3203s)

- **Question:** When the likelihood goes to infinity, why is there a minus sign involved in the discussion?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:53:23](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3203s)

- **End:** [00:54:05](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3245s)

- **Addresses:** 5

- **Answer:** The presenter clarifies that the minus sign refers to minimizing the negative log-likelihood (a cost function). He explains that when the likelihood goes to infinity, the cost function goes to negative infinity, representing an unbounded optimization problem where a solution may not exist.



**Answer status:** Fully answered.



6. Symmetry and objective value
**Question**




- **Speaker:** Audience member

- **Start:** [00:54:26](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3266s)

- **End:** [00:54:34](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3274s)

- **Question:** Does the value of the function remain the same when you permute the groups?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:54:39](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3279s)

- **End:** [00:55:33](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3333s)

- **Addresses:** 6

- **Answer:** The presenter confirms that the function value is indeed unchanged because it is a sum over all clusters. He clarifies that while the optimal *value* remains the same, the specific parameter *point* in the space where that optimum is attained changes.



**Answer status:** Fully answered.



7. Maximizing the likelihood algorithm
**Question**




- **Speaker:** Audience member

- **Start:** [00:55:53](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3353s)

- **End:** [00:56:01](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3361s)

- **Question:** How can we maximize the likelihood?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [00:56:03](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3363s)

- **End:** [01:03:07](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3787s)

- **Addresses:** 7

- **Answer:** The presenter introduces the Expectation-Maximization (EM) algorithm. He explains it as an iterative alternating approach that uses a surrogate lower-bound function (l-bar) to simplify the objective and approximate the true maximum step by step.



**Answer status:** Fully answered.



8. Definition of surrogate function parameters
**Question**




- **Speaker:** Audience member

- **Start:** [01:02:39](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3759s)

- **End:** [01:02:41](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3761s)

- **Question:** Is it confusing that the function 𝐿 has two parameters?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [01:02:41](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3761s)

- **End:** [01:03:09](https://www.youtube.com/watch?v=DxeTZ_CuQ3o&t=3789s)

- **Addresses:** 8

- **Answer:** The presenter clarifies that while the surrogate 𝐿-bar appears to have two parameters, only the first is the real function argument, while the second indicates the location where the surrogate is defined/anchored to the true function.



**Answer status:** Fully answered.