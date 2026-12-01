Questions and Answers During the Video
1. Benefits of adding search to bots
**Question**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:00:41](https://www.youtube.com/watch?v=phWxl0nkgKk&t=41s)

- **End:** [00:00:52](https://www.youtube.com/watch?v=phWxl0nkgKk&t=52s)

- **Question:** If we could add search behavior to our bots, how much of a difference would it make compared to acting instantly?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:01:31](https://www.youtube.com/watch?v=phWxl0nkgKk&t=91s)

- **End:** [00:01:58](https://www.youtube.com/watch?v=phWxl0nkgKk&t=118s)

- **Addresses:** 1

- **Answer:** Adding search reduced the exploitability by about 7X. To achieve a similar performance gain without search, one would need to scale the model's parameters by about 100,000X.



**Answer status:** Fully answered



2. Why was search not considered before in poker?
**Question**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:02:42](https://www.youtube.com/watch?v=phWxl0nkgKk&t=162s)

- **End:** [00:02:58](https://www.youtube.com/watch?v=phWxl0nkgKk&t=178s)

- **Question:** Why wasn't search considered in poker before, despite its success in chess and go?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:03:00](https://www.youtube.com/watch?v=phWxl0nkgKk&t=180s)

- **End:** [00:03:46](https://www.youtube.com/watch?v=phWxl0nkgKk&t=226s)

- **Addresses:** 2

- **Answer:** Cultural differences meant poker research grew out of game theory and reinforcement learning rather than chess/go backgrounds; scaling search makes experiments more expensive and unpleasant; competition incentives (ACPC) limited test-time resources; and researchers underestimated the magnitude of performance improvement search would provide.



**Answer status:** Fully answered



3. Example of search algorithms
**Question**




- **Speaker:** Audience member

- **Start:** [00:11:40](https://www.youtube.com/watch?v=phWxl0nkgKk&t=700s)

- **End:** [00:11:42](https://www.youtube.com/watch?v=phWxl0nkgKk&t=702s)

- **Question:** Can you give an example of search?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:11:42](https://www.youtube.com/watch?v=phWxl0nkgKk&t=702s)

- **End:** [00:12:06](https://www.youtube.com/watch?v=phWxl0nkgKk&t=726s)

- **Addresses:** 3

- **Answer:** Monte Carlo tree search, breadth-first search, depth-first search, and Chain of Thought are all examples of search as they leverage extra compute at test time.



**Answer status:** Fully answered



4. What is the action space for the model?
**Question**




- **Speaker:** Audience member

- **Start:** [00:27:22](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1642s)

- **End:** [00:27:26](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1646s)

- **Question:** What is the action space here for the model?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:27:27](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1647s)

- **End:** [00:27:40](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1660s)

- **Addresses:** 4

- **Answer:** The action space for the action prediction model includes all possible actions a player could take in the game, and for the dialogue model, it includes all possible messages that can be sent.



**Answer status:** Fully answered



5. Is this similar to offline RL or does it incorporate exploration?
**Question**




- **Speaker:** Audience member

- **Start:** [00:33:14](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1994s)

- **End:** [00:33:18](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1998s)

- **Question:** Is this similar to offline RL or does it incorporate exploration?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:33:18](https://www.youtube.com/watch?v=phWxl0nkgKk&t=1998s)

- **End:** [00:34:14](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2054s)

- **Addresses:** 5

- **Answer:** It is similar to other works that utilize a KL penalty, which has also been used in AlphaStar, but while AlphaStar used it for exploration, the PIKLe algorithm uses it to better imitate humans and incorporate theory of mind.



**Answer status:** Fully answered



6. Does the dialogue model learn an internal world model?
**Question**




- **Speaker:** Audience member

- **Start:** [00:40:47](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2447s)

- **End:** [00:40:55](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2455s)

- **Question:** Do you think the dialogue model is learning an internal world model to be so good at predicting moves?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:40:55](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2455s)

- **End:** [00:41:22](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2482s)

- **Addresses:** 6

- **Answer:** No, the intent conditioning is designed to relieve the dialogue model of having to learn a world model; instead, the system feeds it specific planned moves for itself and the dialogue partner.



**Answer status:** Fully answered



7. Criteria for selecting the next game to conquer
**Question**




- **Speaker:** Audience member

- **Start:** [00:43:21](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2601s)

- **End:** [00:43:28](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2608s)

- **Question:** Looking forward to the next two to three years, what criteria will you use to select the next game to try to conquer?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:43:28](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2608s)

- **End:** [00:44:23](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2663s)

- **Addresses:** 7

- **Answer:** The team does not intend to work on games anymore as the goal is moving toward generality, where games serve as benchmarks rather than the ultimate target of research.



**Answer status:** Fully answered



8. Are you concerned about AI's potential in real-world deception?
**Question**




- **Speaker:** Audience member

- **Start:** [00:45:21](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2721s)

- **End:** [00:45:28](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2728s)

- **Question:** Are you concerned about AI's ability to compete with humans in real-world diplomatic strategic negotiation and deception tasks?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:45:29](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2729s)

- **End:** [00:46:17](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2777s)

- **Addresses:** 8

- **Answer:** Cicero is designed specifically for the game of Diplomacy and cannot be used out of the box for other tasks, though the techniques are general, and it is possible to see them entering real-world negotiations in the coming years.



**Answer status:** Fully answered



9. Communication between model modules
**Question**




- **Speaker:** Audience member

- **Start:** [00:48:24](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2904s)

- **End:** [00:48:52](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2932s)

- **Question:** How does the communication between different modules of the model look like, and in the future, will we have a big policy net for all tasks or separate language modules?



**Answer**


**Response segment 1**




- **Speaker:** Noam Brown (Presenter)

- **Start:** [00:48:53](https://www.youtube.com/watch?v=phWxl0nkgKk&t=2933s)

- **End:** [00:50:18](https://www.youtube.com/watch?v=phWxl0nkgKk&t=3018s)

- **Addresses:** 9

- **Answer:** The action for the agent and partner are converted into a natural language string and fed into the dialogue model, keeping it all "text in, text out." In the future, the goal is towards a foundational model, though text interfaces might be a current bottleneck.



**Answer status:** Fully answered