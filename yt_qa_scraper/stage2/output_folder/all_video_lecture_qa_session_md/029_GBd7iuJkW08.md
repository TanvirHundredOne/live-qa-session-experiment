Questions and Answers During the Video
1. What makes a world model better?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:02:44](https://www.youtube.com/watch?v=GBd7iuJkW08&t=164s)

- **End:** [00:02:46](https://www.youtube.com/watch?v=GBd7iuJkW08&t=166s)

- **Question:** As an autoregressive researcher, what would you do to make this world model better?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:02:48](https://www.youtube.com/watch?v=GBd7iuJkW08&t=168s)

- **End:** [00:03:40](https://www.youtube.com/watch?v=GBd7iuJkW08&t=220s)

- **Addresses:** 1

- **Answer:** To make a world model better, there are three design components: having a good state representation, a good transition model to understand underlying grounding rules like gravity, and a good dynamics model that reacts appropriately to actions.



**Answer status:** Fully answered



2. Does the latent space prediction matter?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:05:32](https://www.youtube.com/watch?v=GBd7iuJkW08&t=332s)

- **End:** [00:05:34](https://www.youtube.com/watch?v=GBd7iuJkW08&t=334s)

- **Question:** So why does it matter [to compare prediction and target in the latent space]?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:05:35](https://www.youtube.com/watch?v=GBd7iuJkW08&t=335s)

- **End:** [00:06:17](https://www.youtube.com/watch?v=GBd7iuJkW08&t=377s)

- **Addresses:** 2

- **Answer:** It matters because of the uncertainty in the world. Humans do not predict at the raw pixel level; there is inherent uncertainty and specific areas of interest. This architecture tries to deal with predictive information in the latent space to make predictions more meaningful and human-like.



**Answer status:** Fully answered



3. Do we need to train the JEPA encoder from scratch?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:09:03](https://www.youtube.com/watch?v=GBd7iuJkW08&t=543s)

- **End:** [00:09:11](https://www.youtube.com/watch?v=GBd7iuJkW08&t=551s)

- **Question:** Do we actually have to train the JEPA encoder to get the meaningful abstraction for planning?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:09:12](https://www.youtube.com/watch?v=GBd7iuJkW08&t=552s)

- **End:** [00:09:20](https://www.youtube.com/watch?v=GBd7iuJkW08&t=560s)

- **Addresses:** 3

- **Answer:** No, a pre-trained DINO encoder can fulfill that role as well.



**Answer status:** Fully answered



4. Is the JEPA representation how humans think?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:09:43](https://www.youtube.com/watch?v=GBd7iuJkW08&t=583s)

- **End:** [00:09:56](https://www.youtube.com/watch?v=GBd7iuJkW08&t=596s)

- **Question:** Is this the past representation what really humans do, like are we patchifying the image to predict the next step?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:09:56](https://www.youtube.com/watch?v=GBd7iuJkW08&t=596s)

- **End:** [00:09:57](https://www.youtube.com/watch?v=GBd7iuJkW08&t=597s)

- **Addresses:** 4

- **Answer:** Probably not.



**Answer status:** Fully answered



5. What happens if the object-centric representation is not faithful?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:30:48](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1848s)

- **End:** [00:30:52](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1852s)

- **Question:** What happens if object-centric representation is not faithful?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:30:52](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1852s)

- **End:** [00:31:18](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1878s)

- **Addresses:** 5

- **Answer:** A little bit of error is fine because masking object slots provides an inductive bias even if the masking is not perfect. Some minor errors are acceptable, but if it is really bad, it does not work.



**Answer status:** Fully answered



6. Is there any way to recover the true causal graph?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:31:19](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1879s)

- **End:** [00:31:21](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1881s)

- **Question:** Is there any way to recover the true causal graph?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:31:22](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1882s)

- **End:** [00:31:34](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1894s)

- **Addresses:** 6

- **Answer:** No, in our method there are confounders, so we cannot recover the true causal graph. Also, it is often hard to define what the true causal graph is in many scenarios.



**Answer status:** Fully answered



7. How to select the number of objects to mask?
**Question**




- **Speaker:** Hazel Nam

- **Start:** [00:31:34](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1894s)

- **End:** [00:31:37](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1897s)

- **Question:** How to select the number of objects to mask?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [00:31:38](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1898s)

- **End:** [00:32:17](https://www.youtube.com/watch?v=GBd7iuJkW08&t=1937s)

- **Addresses:** 7

- **Answer:** Since we have a fixed number of slots and the actual number of objects varies depending on the frame, you should decide the number of masks based on data statistics. Just guess the ideal amount, which is ideally just one foreground object, and sweep to find the perfect number.



**Answer status:** Fully answered



8. Can world models transfer to physical AI/robotics?
**Question**




- **Speaker:** Audience member

- **Start:** [01:00:05](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3605s)

- **End:** [01:00:14](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3614s)

- **Question:** How does world models transfer to physical AI space, like how can we see them moving forward in robotic space?



**Answer**


**Response segment 1**




- **Speaker:** Lucas Maes

- **Start:** [01:00:41](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3641s)

- **End:** [01:01:55](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3715s)

- **Addresses:** 8

- **Answer:** I am very skeptical that the current world models have a good understanding of the physical world required for complex robotics. Current approaches still have limitations in understanding long-term planning and stochastic environments.



**Response segment 2**




- **Speaker:** Hazel Nam

- **Start:** [01:01:58](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3718s)

- **End:** [01:02:12](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3732s)

- **Addresses:** 8

- **Answer:** Professor Sher Young at NYU has an opinion that world models can serve as evaluators for policies.



**Answer status:** Fully answered



9. Is prediction loss alone insufficient to learn a world model?
**Question**




- **Speaker:** Audience member

- **Start:** [01:02:18](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3738s)

- **End:** [01:02:28](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3748s)

- **Question:** Masking is shown to improve predictions but is it really necessary to learn the world model? Does it mean that prediction loss alone is insufficient?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [01:02:29](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3749s)

- **End:** [01:03:03](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3783s)

- **Addresses:** 9

- **Answer:** If you only use prediction loss with object-centric representation, the model might learn self-dynamics shortcuts and not guarantee interaction-based dynamics. While I won't say it is insufficient, masking reinforces the model to learn the object dynamics.



**Answer status:** Fully answered



10. How does CJ JEPA plan beyond the next frame?
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:07](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3787s)

- **End:** [01:03:13](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3793s)

- **Question:** Do you have any insights on how CJ JEPA learns to plan ahead beyond just the next frame?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [01:03:24](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3804s)

- **End:** [01:03:42](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3822s)

- **Addresses:** 10

- **Answer:** We follow the evaluation method of the DINO model, doing it autoregressively with the predicted feature frame to reach long-horizon planning.



**Answer status:** Fully answered



11. What would a JEPA native agent architecture look like compared to current LLM based agents?
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:57](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3837s)

- **End:** [01:04:03](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3843s)

- **Question:** What would a JEPA native agent architecture look like compared to current LLM based agents?



**Answer**


**Response segment 1**




- **Speaker:** Lucas Maes

- **Start:** [01:04:22](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3862s)

- **End:** [01:05:18](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3918s)

- **Addresses:** 11

- **Answer:** The key difference is that world models learn action-conditioned dynamics, unlike LLMs. By construction, world models allow for planning using control theory concepts like model predictive control, enabling zero-shot agents without the post-training often required for LLMs.



**Answer status:** Fully answered



12. Are JEPA models less prone to hallucination than transformer-based models?
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:27](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3927s)

- **End:** [01:05:39](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3939s)

- **Question:** Do you think JEPA models are less prone to hallucination than transformer-based models since they hopefully learn a more accurate representation of the world?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [01:05:44](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3944s)

- **End:** [01:06:33](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3993s)

- **Addresses:** 12

- **Answer:** JEPA is an energy-based model, which evaluates if a predicted future makes sense or is plausible, making the representation more suitable for world models compared to just predicting full pixel space.



**Response segment 2**




- **Speaker:** Lucas Maes

- **Start:** [01:06:36](https://www.youtube.com/watch?v=GBd7iuJkW08&t=3996s)

- **End:** [01:07:55](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4075s)

- **Addresses:** 12

- **Answer:** Hallucination can still happen if you don't learn a good model, but it is not the same as LLM hallucination because world models are grounded. Another source of "hallucination" could arise during planning if the optimizer suggests actions not meaningful for the real world.



**Answer status:** Fully answered



13. Are world models better than diffusion-based models for robot control?
**Question**




- **Speaker:** Audience member

- **Start:** [01:08:03](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4083s)

- **End:** [01:08:07](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4087s)

- **Question:** Are world models better than the diffusion based models for robot control?



**Answer**


**Response segment 1**




- **Speaker:** Hazel Nam

- **Start:** [01:08:12](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4092s)

- **End:** [01:08:17](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4097s)

- **Addresses:** 13

- **Answer:** World models can still use diffusion models.



**Response segment 2**




- **Speaker:** Lucas Maes

- **Start:** [01:08:21](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4101s)

- **End:** [01:08:32](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4112s)

- **Addresses:** 13

- **Answer:** Yes, you could use a diffusion model to train JEPA. Both have advantages and limitations.



**Answer status:** Fully answered



14. Might using model predictive control as a grounding signal be an efficient way at getting longer horizon behavior?
**Question**




- **Speaker:** Audience member

- **Start:** [01:08:42](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4122s)

- **End:** [01:09:14](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4154s)

- **Question:** Do you think combining approaches, turning up a lot of compute on something like an autoregressive controller for a relatively long horizon and then distilling those back down into policies, might be an efficient way at getting some longer horizon behavior for one of those problems?



**Answer**


**Response segment 1**




- **Speaker:** Lucas Maes

- **Start:** [01:09:25](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4165s)

- **End:** [01:10:45](https://www.youtube.com/watch?v=GBd7iuJkW08&t=4245s)

- **Addresses:** 14

- **Answer:** Yes, you can train policies that way. You can use world models directly for zero-shot action optimization or train reinforcement learning policies on top of pre-trained models. In the future, we could have a system where you distill predictions from planning and model predictive control into a direct policy that outputs the action.



**Answer status:** Fully answered