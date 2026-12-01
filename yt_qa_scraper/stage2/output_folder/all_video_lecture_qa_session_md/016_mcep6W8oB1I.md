Questions and Answers During the Video
1. Temperature selection strategy
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:52:10](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3130s)

- **End:** [00:52:18](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3138s)

- **Question:** When you get alternating responses from the models, do you select really high temperatures or do you keep it pretty close to the temperature value that's also [on] the model?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [00:52:19](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3139s)

- **End:** [00:52:37](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3157s)

- **Addresses:** 1

- **Answer:** We tried experiments with different temperatures, but we found that using different sampling strategies like P and K combinations worked better than just relying on temperature.



**Answer status:** Fully answered



2. Red teaming at scale
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:52:59](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3179s)

- **End:** [00:53:13](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3193s)

- **Question:** Curious your thoughts on doing [red teaming] at scale and like what are the different tactics and techniques?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [00:53:14](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3194s)

- **End:** [00:53:29](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3209s)

- **Addresses:** 2

- **Answer:** For red teaming at scale, there is a paper called GPTFuzzer that uses powerful LLMs to jailbreak other LLMs, and there was also a DeepMind paper on the topic.



**Answer status:** Fully answered



3. Risks of using open-source models for bad actors
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:55:56](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3356s)

- **End:** [00:56:15](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3375s)

- **Question:** Creating datasets is pretty important but I know there also [is a] question like if you're open source[ing] data sets, like, for you, [are you] after just telling bad actors how to use models for that [harmful purposes]? And so I guess what's your take on that idea?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [00:57:34](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3454s)

- **End:** [00:57:42](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3462s)

- **Addresses:** 3

- **Answer:** It's more like a gradient of things that you need to do for safety and safeguarding against that.



**Answer status:** Partially answered



4. Potential model collapse from synthetic data
**Question**




- **Speaker:** Unknown audience member

- **Start:** [00:57:47](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3467s)

- **End:** [00:58:05](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3485s)

- **Question:** Recently been some papers about like retraining on data, you know, getting to collapse models. I mean obviously like not the case [here], but if you're using LLM data for fine tuning, have you seen any potential risks you're worried about from that? And [how do you] prevent that?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [00:58:06](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3486s)

- **End:** [00:58:49](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3529s)

- **Addresses:** 4

- **Answer:** So far, these synthetic datasets are good and turn regular language models into chatbots as good as the experience with ChatGPT, although one risk is that if you train on model-generated data and then evaluate on a benchmark, you might see inflated results because of that doping-like effect.



**Answer status:** Fully answered



5. Total cost of the Zephyr model
**Question**




- **Speaker:** Unknown audience member (via Zoom)

- **Start:** [01:00:27](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3627s)

- **End:** [01:00:46](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3646s)

- **Question:** It seems like another axis you might beat ChatGPT on is on cost, so I wondered what your total budget was or your total cost was to produce your model that beat them?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [01:00:47](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3647s)

- **End:** [01:00:56](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3656s)

- **Addresses:** 5

- **Answer:** The Zephyr 7B model training cost was just four hours on 16 A100s, which is less than $50.



**Response segment 2**




- **Speaker:** Nazneen Rajani

- **Start:** [01:01:05](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3665s)

- **End:** [01:01:49](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3709s)

- **Addresses:** 5

- **Answer:** While the training cost was low, the overall cost, including the human-annotated data for the other projects, was quite a bit; specifically, we spent about half a million buying 20,000 dialogues of human preferences and 10,000 instruction demonstration pairs.



**Answer status:** Fully answered



6. Iterative bias correction in evaluation
**Question**




- **Speaker:** Unknown audience member

- **Start:** [01:02:37](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3757s)

- **End:** [01:03:02](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3782s)

- **Question:** In these types of evaluations, how sensitive to the prompt do you find the model to be? You found that it has [a left] bias. What's stopping you from saying the distribution should be a uniform distribution, [the] distribution should be normal, and just kind of playing iteratively to see how [it responds]?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [01:03:03](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3783s)

- **End:** [01:04:47](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3887s)

- **Addresses:** 6

- **Answer:** We did not study which specific prompts or tasks were triggering the bias, but we found that making every model's output equally likely to appear on the left and right sides helps mitigate this bias, and prompting the model to be aware of its own bias causes it to flip the bias, so randomization is a more reliable approach.



**Answer status:** Fully answered



7. Shuffling prompts to de-bias results
**Question**




- **Speaker:** Unknown audience member

- **Start:** [01:05:39](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3939s)

- **End:** [01:05:54](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3954s)

- **Question:** Is there other approaches where you can prompt them out by shuffling the prompts and then [de-bias] the results?



**Answer**


**Response segment 1**




- **Speaker:** Nazneen Rajani

- **Start:** [01:05:55](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3955s)

- **End:** [01:06:58](https://www.youtube.com/watch?v=mcep6W8oB1I&t=4018s)

- **Addresses:** 7

- **Answer:** Yes, by creating combinations of models and shuffling which model appears on the left or right, we ensure that every model's output is equally likely to be on the left or the right side, which effectively dilutes the position bias.



**Answer status:** Fully answered