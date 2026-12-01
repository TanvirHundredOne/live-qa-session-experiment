Questions and Answers During the Video
1. Process for introducing new model features
**Question**




- **Speaker:** Audience member

- **Start:** [00:32:44](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=1964s)

- **End:** [00:32:57](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=1977s)

- **Question:** What is the process that you follow in order to see how a new thing you're trying to push out goes from launching that particular feature or behavior to actually inducing that into models?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:33:04](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=1984s)

- **End:** [00:34:47](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2087s)

- **Addresses:** The entire question

- **Answer:** She describes it as "de-risking," where one identifies what data to collect and how to collect it. You can take a base configuration or model, retrain it with the data change, and evaluate the effect on established metrics. Other cheaper approaches include incremental training (SFT), retraining the reward model, or creating a new evaluator for the task. It involves creating prompts in an environment, exercising the model at scale, and calibrating the result if the model does not learn as expected.



**Answer status:** Fully answered



2. Incorporating inferred rewards
**Question**




- **Speaker:** Audience member

- **Start:** [00:42:27](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2547s)

- **End:** [00:42:52](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2572s)

- **Question:** I'm just curious thinking about inferred rewards from the data from a certain group of people that will have some internal reward mechanism guiding to make a decision, and then using that to inject such an insight into your model design reward like a universal rewarding model.



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:42:54](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2574s)

- **End:** [00:43:24](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2604s)

- **Addresses:** The entire question

- **Answer:** She states that there are certainly various approaches to how you construct a reward, such as simple rewards or training an inverse reward model. The approach taken depends on the specific task and what one wants to optimize the model for.



**Answer status:** Fully answered



3. Categories of tasks that are under-researched
**Question**




- **Speaker:** Audience member

- **Start:** [00:49:27](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2967s)

- **End:** [00:49:33](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2973s)

- **Question:** Is there any like category of tasks that we are not doing enough research on right now?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:49:37](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=2977s)

- **End:** [00:50:11](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3011s)

- **Addresses:** The entire question

- **Answer:** She notes that creative writing and emotional intelligence are categories that lack sufficient frontier benchmarks or open-source research compared to tasks that are easier to measure (like math or competitive programming).



**Answer status:** Fully answered



4. Prioritizing objective vs. subjective research
**Question**




- **Speaker:** Audience member

- **Start:** [00:50:30](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3030s)

- **End:** [00:50:38](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3038s)

- **Question:** Like would it be better to just take all the researchers and put them on the things that are objective and you can move very fast?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:50:39](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3039s)

- **End:** [00:53:30](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3210s)

- **Addresses:** The entire question

- **Answer:** She suggests that moving fast is currently facilitated by using AI itself to help researchers move faster. She notes that infrastructure is a major bottleneck; if you don't build infrastructure with multimodal capabilities as a first-class citizen, then progressing on complex tasks becomes slower. It is a matter of prioritizing what to focus on at any given time.



**Answer status:** Fully answered



5. Taking on context and rubrics
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:45](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3225s)

- **End:** [00:53:57](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3237s)

- **Question:** So what's your take on context and rubric explores? Basically, when the model checks the turn's context and updates how we should score the same parameter based on that turn.



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:53:59](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3239s)

- **End:** [00:54:18](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3258s)

- **Addresses:** The entire question

- **Answer:** She states that rubric-based grading is generally very powerful, provided that you optimize for the intended outcomes and ensure there are no reward hacks.



**Answer status:** Fully answered



6. AI integration in creative workflows
**Question**




- **Speaker:** Audience member

- **Start:** [00:54:19](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3259s)

- **End:** [00:54:26](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3266s)

- **Question:** How do you imagine AI will be used by creatives if not just generating entire works on their own? How will they be integrated in their creative flow?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:54:28](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3268s)

- **End:** [00:54:57](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3297s)

- **Addresses:** The entire question

- **Answer:** She envisions AI being used similarly to creative tools like Figma or Adobe, moving towards more collaborative "co-creation" rather than just using it as a standalone tool. This could involve live brainstorming, real-time generation, and publishing work together as a companion relationship.



**Answer status:** Fully answered



7. Preventing mode collapse in creative tasks
**Question**




- **Speaker:** Audience member

- **Start:** [00:55:55](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3355s)

- **End:** [00:56:10](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3370s)

- **Question:** How do you prevent the model from converging into like the new like reference like Airbnb listings all looking the same, like how do you inject some creativity diversity?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:56:12](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3372s)

- **End:** [00:57:13](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3433s)

- **Addresses:** The entire question

- **Answer:** She explains that one way is to preserve the diversity/distribution from the base model during RL. Another way is using RLAIF (Reinforcement Learning from AI Feedback) to create synthetic pairwise comparisons that induce specific diversity, discouraging the model from simply following the "mean average consumer" preference (like overusing certain emojis or markdown).



**Answer status:** Fully answered



8. Diagnosing model bugs
**Question**




- **Speaker:** Audience member

- **Start:** [00:57:28](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3448s)

- **End:** [00:57:43](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3463s)

- **Question:** How do you go about diagnosing like problems and bugs in the models and do you do it qualitatively or is it more...?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:57:44](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3464s)

- **End:** [00:58:52](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3532s)

- **Addresses:** The entire question

- **Answer:** She explains it involves significant qualitative work, especially for behavioral issues like refusals. It involves playing with the model to identify "weirdnesses" in outputs. While automatic checks (evals) are helpful for specific behaviors one wants to avoid, identifying nuanced issues requires manual exploration to see if a behavior is persistent and problematic.



**Answer status:** Fully answered



9. Compute limitations for creative tasks
**Question**




- **Speaker:** Audience member

- **Start:** [00:59:00](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3540s)

- **End:** [00:59:25](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3565s)

- **Question:** For those problems [subjective/creative dimensions], do you think that compute is still very much a limitation or you think that we're kind of getting to the point where there's going to be improvements in our models or data sets and evolution?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [00:59:26](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3566s)

- **End:** [00:59:58](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3598s)

- **Addresses:** The entire question

- **Answer:** She states that while efficiency is important, the assumption with more test-time compute is that models can keep improving. She is hopeful that with more compute, models will eventually achieve super-human skill in things like inventing new interaction paradigms, though that is a very high bar.



**Answer status:** Fully answered



10. Verifying synthetic data
**Question**




- **Speaker:** Audience member

- **Start:** [01:00:10](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3610s)

- **End:** [01:00:16](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3616s)

- **Question:** How do you verify the synthetic reference data you generate?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:00:24](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3624s)

- **End:** [01:01:13](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3673s)

- **Addresses:** The entire question

- **Answer:** She explains that because synthetic data doesn't necessarily need to be large in volume, manual inspection is feasible. Other methods include using human labelers or even another well-covered AI model as a "meta-eval" to verify the data.



**Answer status:** Fully answered



11. Instruction diversity vs. execution quality
**Question**




- **Speaker:** Audience member

- **Start:** [01:01:19](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3679s)

- **End:** [01:01:45](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3705s)

- **Question:** What do you think about like the diversity and quality [in synthetic data]? There's been recent code generation papers where they put instruction diversity as more important than code execution quality, and filtering for quality actually led to a poor training outcome.



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:01:46](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3706s)

- **End:** [01:02:15](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3735s)

- **Addresses:** The entire question

- **Answer:** She notes that the answer depends heavily on the specific task. If synthetic data collapses certain modes, it hurts training; if it is diverse, it might recover at scale. It is hard to give a definitive answer because it is highly dependent on the use case.



**Answer status:** Fully answered



12. Are LLMs losing money to serve?
**Question**




- **Speaker:** Audience member

- **Start:** [01:02:29](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3749s)

- **End:** [01:03:03](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3783s)

- **Question:** My impression has been that at the current stage it's actually losing money to serve all these models to produce the products. Is that true or what is being done to bring down the cost?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:03:12](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3792s)

- **End:** [01:04:33](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3873s)

- **Addresses:** The entire question

- **Answer:** [Inaudible/Partial Answer regarding developers]. She does not confirm or deny the business financials directly, focusing on the development side of efficiency.



**Answer status:** Partially answered



13. Source of cost reduction
**Question**




- **Speaker:** Audience member

- **Start:** [01:04:36](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3876s)

- **End:** [01:04:47](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3887s)

- **Question:** Is most of the cost reduction coming from like infrastructure improvements or can better models or better algorithms also contribute to lower cost?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:04:52](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3892s)

- **End:** [01:05:25](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3925s)

- **Addresses:** The entire question

- **Answer:** She explains that the cost of model training might decrease, but scaling remains linear. She states that it is hard to know exactly how costs will shift.



**Answer status:** Fully answered



14. LLMs in robotics/embodied AI
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:31](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3931s)

- **End:** [01:05:35](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3935s)

- **Question:** How do you envision LLMs could be used in other fields such as robotics or embodied AI?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:05:36](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3936s)

- **End:** [01:06:13](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3973s)

- **Addresses:** The entire question

- **Answer:** She believes that future AIs will involve building data centers for robotics. She mentions awareness of companies like PI using RLAIF/RL for robotics tasks, noting that data availability is the main limitation and bottleneck.



**Answer status:** Fully answered



15. Visibility into other model components
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:21](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=3981s)

- **End:** [01:06:46](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4006s)

- **Question:** From the developer or the researcher point of view at Anthropic and OpenAI, what's the visibility for you into other components of the model and how easy is it for you to learn say the pre-training of GPT while you are responsible for part of the post-training?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:06:48](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4008s)

- **End:** [01:07:18](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4038s)

- **Addresses:** The entire question

- **Answer:** She states that she mostly worked on the post-training side. While one cannot run pre-training alone, one can join teams working on those components to get visibility or contribute data sets to tasks they are interested in.



**Answer status:** Fully answered



16. Using AI agents as co-workers
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:22](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4042s)

- **End:** [01:07:29](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4049s)

- **Question:** Do you have any co-workers who are AIs right now and do you use like agents and a kind of co-worker relationship right now?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:07:31](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4051s)

- **End:** [01:08:16](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4096s)

- **Addresses:** The entire question

- **Answer:** She uses ChatGPT regularly but doesn't feel it is a "co-worker." She mentions a pair-programming tool where the model can see/edit code, which is a more natural co-working form factor, but technology-wise, she feels they are not quite there yet.



**Answer status:** Fully answered



17. The gap in autonomous co-working
**Question**




- **Speaker:** Audience member

- **Start:** [01:08:25](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4105s)

- **End:** [01:08:42](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4122s)

- **Question:** Do you have any ideas for like what's missing in having an autonomous like co-worker partner? Like what's the gap between that and something like a peer that you could have on Slack?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:08:43](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4123s)

- **End:** [01:09:44](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4184s)

- **Addresses:** The entire question

- **Answer:** She identifies the gap as social intelligence and human-like capabilities. This includes being able to generate things in real-time, being "smart" about collaboration (not taking agency from the human), and speech-to-speech interaction. It involves architectural changes and multimodality to allow real-time conversation while pointing at references.



**Answer status:** Fully answered



18. Research-based vs. traditional product development
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:46](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4186s)

- **End:** [01:09:53](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4193s)

- **Question:** In your experience, which are the biggest differences between traditional product development and research-driven product development?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:09:54](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4194s)

- **End:** [01:10:59](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4259s)

- **Addresses:** The entire question

- **Answer:** Traditional development follows a cycle of PRDs, designers, and software engineers. Research-driven products often emerge from a research team's impressive demo, after which the product is shaped around the capability. Sometimes both product and research teams start together ad-hoc, as was the case with the 'Canvas' feature.



**Answer status:** Fully answered



19. Using the real world as an RL environment for creative tasks
**Question**




- **Speaker:** Audience member

- **Start:** [01:11:05](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4265s)

- **End:** [01:11:18](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4278s)

- **Question:** For fundamentally unverifiable domains like creative writing or visual art, have you thought about using the real world as an RL environment, social media virality or competition results as a reward?



**Answer**


**Response segment 1**




- **Speaker:** Karina Nguyen

- **Start:** [01:11:19](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4279s)

- **End:** [01:11:32](https://www.youtube.com/watch?v=gLwiPrwUDJ8&t=4292s)

- **Addresses:** The entire question

- **Answer:** She notes it is interesting and that while nobody has fully started that, it looks reasonable, especially given that creative writing has objective measures like competitions and prizes.



**Answer status:** Partially answered