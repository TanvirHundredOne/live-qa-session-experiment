Questions and Answers During the Video
1. POMDP Training and Learning
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:10:53](https://www.youtube.com/watch?v=Luza51nFG0E&t=653s)

- **End:** [00:10:58](https://www.youtube.com/watch?v=Luza51nFG0E&t=658s)

- **Question:** How does the reasoning robot handle the training part?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:10:58](https://www.youtube.com/watch?v=Luza51nFG0E&t=658s)

- **End:** [00:11:46](https://www.youtube.com/watch?v=Luza51nFG0E&t=706s)

- **Addresses:** 1

- **Answer:** The presenter explains that for the earlier work described, they learned the probability models offline using supervised learning on a separate set of tasks. For all subsequent work presented in the talk, they use reinforcement learning, specifically using expectation-maximization to build up models of what the actions are doing as the workflow is executed.



**Answer status:** Fully answered



2. Source of Task and Worker Differences
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:13:48](https://www.youtube.com/watch?v=Luza51nFG0E&t=828s)

- **End:** [00:13:54](https://www.youtube.com/watch?v=Luza51nFG0E&t=834s)

- **Question:** Could the differences observed be due to task differences rather than just worker differences?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:13:56](https://www.youtube.com/watch?v=Luza51nFG0E&t=836s)

- **End:** [00:14:16](https://www.youtube.com/watch?v=Luza51nFG0E&t=856s)

- **Addresses:** 2

- **Answer:** The presenter agrees that task differences are significant. He notes that some problems are inherently much harder, which may necessitate testing workers more rigorously. He adds that there is likely no single optimal parameter value even within a single task, and these requirements vary between tasks.



**Answer status:** Fully answered



3. Interactive Tailoring Literature
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:18:53](https://www.youtube.com/watch?v=Luza51nFG0E&t=1133s)

- **End:** [00:19:04](https://www.youtube.com/watch?v=Luza51nFG0E&t=1144s)

- **Question:** Does the model account for interactive tailoring literature, like scaffolding training by giving workers increasingly difficult examples?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:19:06](https://www.youtube.com/watch?v=Luza51nFG0E&t=1146s)

- **End:** [00:19:24](https://www.youtube.com/watch?v=Luza51nFG0E&t=1164s)

- **Addresses:** 3

- **Answer:** The presenter confirms that education literature has explored similar POMDP models for scaffolding, but notes a key difference in goals: education research focuses on maximizing learning for the student, whereas his model prioritizes getting the most work done at high quality, making the education aspect less critical for his current objectives.



**Answer status:** Fully answered



4. Understanding Impact Sampling Intuition
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:45:57](https://www.youtube.com/watch?v=Luza51nFG0E&t=2757s)

- **End:** [00:46:17](https://www.youtube.com/watch?v=Luza51nFG0E&t=2777s)

- **Question:** Can you explain the intuition behind the optimization, specifically why impact sampling works when it seems to have the same issues as other assessment methods?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:46:20](https://www.youtube.com/watch?v=Luza51nFG0E&t=2780s)

- **End:** [00:47:17](https://www.youtube.com/watch?v=Luza51nFG0E&t=2837s)

- **Addresses:** 4

- **Answer:** The presenter explains that impact sampling calculates the expected impact of relabeling a specific data point. It assesses if a new label would flip the classifier's prediction and weights this by the probability that the label will actually change. If a point has been labeled multiple times and results are consistent, the probability of it changing is low, making it not worth the effort compared to other uncertain points.



**Answer status:** Fully answered



5. Impact Sampling Metaphor
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:47:20](https://www.youtube.com/watch?v=Luza51nFG0E&t=2840s)

- **End:** [00:47:35](https://www.youtube.com/watch?v=Luza51nFG0E&t=2855s)

- **Question:** Is impact sampling like deciding to campaign more in Pennsylvania than California because the impact of flipping a vote in Pennsylvania is higher?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:47:35](https://www.youtube.com/watch?v=Luza51nFG0E&t=2855s)

- **End:** [00:47:45](https://www.youtube.com/watch?v=Luza51nFG0E&t=2865s)

- **Addresses:** 5

- **Answer:** The presenter confirms this is an exact intuitive parallel; the system is trying to influence the outcome by focusing resources where they have the highest expected impact on the classifier's state.



**Answer status:** Fully answered



6. Future of Mixed Initiative Systems
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:47:56](https://www.youtube.com/watch?v=Luza51nFG0E&t=2876s)

- **End:** [00:48:19](https://www.youtube.com/watch?v=Luza51nFG0E&t=2899s)

- **Question:** Regarding the vision of human and AI intelligence, what are the ways you see this discussion of POMDPs and reinforcement learning providing insight into what should be optimized, or is it necessary to have humans provide prior knowledge?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:48:28](https://www.youtube.com/watch?v=Luza51nFG0E&t=2908s)

- **End:** [00:49:26](https://www.youtube.com/watch?v=Luza51nFG0E&t=2966s)

- **Addresses:** 6

- **Answer:** The presenter suggests that all mentioned approaches are important. He highlights that having people specify the utility function is key. Additionally, he notes that while systems often know which actions are most effective, nudging or visualization techniques can guide people toward useful tasks while preserving their freedom to work as they choose, which is particularly vital when working with expert crowd workers.



**Answer status:** Fully answered



7. Handling Classifier Bias
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:50:12](https://www.youtube.com/watch?v=Luza51nFG0E&t=3012s)

- **End:** [00:51:12](https://www.youtube.com/watch?v=Luza51nFG0E&t=3072s)

- **Question:** How do you catch situations where there is full agreement among workers, but it is not what you intended, like reporting versus arguing for a political position?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:51:20](https://www.youtube.com/watch?v=Luza51nFG0E&t=3080s)

- **End:** [00:52:03](https://www.youtube.com/watch?v=Luza51nFG0E&t=3123s)

- **Addresses:** 7

- **Answer:** The presenter states that if there is no ambiguity, there is no signal to pick up, and the only way to identify such issues is by reviewing a sample of the data. However, he expresses his belief that most real-world tasks involve enough ambiguity that these strategies will eventually pick up on the confusion if the requester's original intent was unclear.



**Answer status:** Fully answered



8. Effect of Changing Classifier Architecture
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:52:14](https://www.youtube.com/watch?v=Luza51nFG0E&t=3134s)

- **End:** [00:53:07](https://www.youtube.com/watch?v=Luza51nFG0E&t=3187s)

- **Question:** If I take the dataset generated through reactive learning and change the classifier architecture, do the benefits still remain?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:53:09](https://www.youtube.com/watch?v=Luza51nFG0E&t=3189s)

- **End:** [00:53:59](https://www.youtube.com/watch?v=Luza51nFG0E&t=3239s)

- **Addresses:** 8

- **Answer:** The presenter admits the benefits are specific to the classifier architecture because the data points selected are optimal for that specific model. He suggests that if one switches architectures, the data is no longer optimal, but the existing data still provides a good starting point and one could potentially extend the process to account for multiple architectures or continue re-labeling in the middle.



**Answer status:** Fully answered



9. Incentives and Feedback
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:54:07](https://www.youtube.com/watch?v=Luza51nFG0E&t=3247s)

- **End:** [00:54:14](https://www.youtube.com/watch?v=Luza51nFG0E&t=3254s)

- **Question:** Have you considered changing rewards based on feedback to see how it affects the quality of workers' responses?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:54:22](https://www.youtube.com/watch?v=Luza51nFG0E&t=3262s)

- **End:** [00:54:45](https://www.youtube.com/watch?v=Luza51nFG0E&t=3285s)

- **Addresses:** 9

- **Answer:** The presenter acknowledges that while many things can be done regarding incentives, his team has not studied that dimension, though he believes there are likely strong interactions between his current findings and the incentive process.



**Answer status:** Fully answered



10. Unsupervised or Semi-Supervised Problems
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:54:48](https://www.youtube.com/watch?v=Luza51nFG0E&t=3288s)

- **End:** [00:55:27](https://www.youtube.com/watch?v=Luza51nFG0E&t=3327s)

- **Question:** Have you looked at any unsupervised or semi-supervised problems where the labels themselves are not well-defined and become more precise as you discover them, like in social science research?



**Answer**


**Response segment 1**




- **Speaker:** Dan Weld (Presenter)

- **Start:** [00:55:28](https://www.youtube.com/watch?v=Luza51nFG0E&t=3328s)

- **End:** [00:55:46](https://www.youtube.com/watch?v=Luza51nFG0E&t=3346s)

- **Addresses:** 10

- **Answer:** The presenter notes this is a very interesting problem and mentions that the work on self-improving instructions comes closest to addressing it, as it uses a structured labeling process to identify and refine ambiguities in the labeling criteria.



**Answer status:** Fully answered