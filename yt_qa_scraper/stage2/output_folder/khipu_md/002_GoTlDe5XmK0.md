Questions and Answers During the Video
1. Challenges with cloud infrastructure and experimentation
**Question**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:13:41](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=821s)

- **End:** [00:13:41](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=821s)

- **Question:** How many times you feel you felt that way (spending 90% of time on infrastructure and experiments)?



**Answer**


**Response segment 1**




- **Speaker:** Audience

- **Start:** [00:13:48](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=828s)

- **End:** [00:13:50](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=830s)

- **Addresses:** Rhetorical question regarding shared industry experience.

- **Answer:** Multiple audience members raised their hands in agreement.



**Answer status:** Fully answered



2. Issues with code coupling and reuse
**Question**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:13:58](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=838s)

- **End:** [00:14:10](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=850s)

- **Question:** How many times you had your model running but now you want to reuse some of it and it's impossible because all coupled within the architecture?



**Answer**


**Response segment 1**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:14:10](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=850s)

- **End:** [00:14:13](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=853s)

- **Addresses:** Rhetorical question regarding common development pain points.

- **Answer:** The speaker immediately acknowledges knowing the answer is that it happens frequently.



**Answer status:** Fully answered



3. Reproducibility of experiments
**Question**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:14:14](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=854s)

- **End:** [00:14:30](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=870s)

- **Question:** What about representability [reproducibility] of experiments? When you publish a paper and you want your reviewers to be able to replicate the paper or any experience that you've done... what do you do?



**Answer**


**Response segment 1**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:14:30](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=870s)

- **End:** [00:14:41](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=881s)

- **Addresses:** The challenges of ensuring experiment reproducibility.

- **Answer:** The speaker notes there are existing solutions, but none that solved all the identified problems (infrastructure time, coupling, reproducibility), leading them to develop their own framework, Flambe.



**Answer status:** Fully answered



4. Retrieval-based suggestion context dependence
**Question**




- **Speaker:** Audience Member

- **Start:** [00:19:14](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1154s)

- **End:** [00:19:55](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1195s)

- **Question:** You talk that you use retrieval based methods in order to select suggestions for your agents so how do you deal with the context dependence... for instance because you can control what your agent says but you cannot control what the client says so if the client asks "are you a racist" then the system... can unfortunately select the answer "yes" for instance because "yes" is not a harmful word on itself?



**Answer**


**Response segment 1**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:19:56](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1196s)

- **End:** [00:20:46](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1246s)

- **Addresses:** Context dependence and safety risks in retrieval systems.

- **Answer:** The system leverages a massive, pre-existing database of full past conversations to handle context. Because they train on actual conversational history, the models learn appropriate responses in context.



**Response segment 2**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:21:03](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1263s)

- **End:** [00:21:14](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1274s)

- **Addresses:** Human oversight in the retrieval loop.

- **Answer:** The agent acts as a necessary human filter, as they do not provide suggestions directly to the client; they must select/approve the response first.



**Answer status:** Fully answered



5. Learning from different agent skill levels
**Question**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:21:16](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1276s)

- **End:** [00:21:44](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1304s)

- **Question:** Which agents will be learned from? Should we learn from the more trained agents for the average agent and can we do better than any of those? Can we simply raise the bar for all our agents, the best, the more trained and the less trained?



**Answer**


**Response segment 1**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:21:45](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1305s)

- **End:** [00:21:52](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1312s)

- **Addresses:** The challenge of selecting data sources for model improvement.

- **Answer:** This is explicitly identified as an open challenge the team is currently working on: how to select who to learn from to further improve agent performance.



**Answer status:** Fully answered



6. Feedback mechanism for offensive suggestions
**Question**




- **Speaker:** Audience Member

- **Start:** [00:21:54](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1314s)

- **End:** [00:22:00](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1320s)

- **Question:** Yeah and what questions to ask to your agent like this answer is offensive for instance and they can tag it?



**Answer**


**Response segment 1**




- **Speaker:** Nicolas D'Ippolito

- **Start:** [00:22:01](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1321s)

- **End:** [00:22:07](https://www.youtube.com/watch?v=GoTlDe5XmK0&t=1327s)

- **Addresses:** Handling offensive content suggestions.

- **Answer:** The speaker suggests that the issue of an offensive answer being suggested would not happen because they curate/create the answers themselves.



**Answer status:** Fully answered