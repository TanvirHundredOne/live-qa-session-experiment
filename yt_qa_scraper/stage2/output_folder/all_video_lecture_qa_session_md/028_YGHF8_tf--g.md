Questions and Answers During the Video
1. Questions on Autoencoders and Causality
**Question**




- **Speaker:** Audience member

- **Start:** [00:18:45](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1125s)

- **End:** [00:18:52](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1132s)

- **Question:** Are the autoencoders used in your architecture causal?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:18:55](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1135s)

- **End:** [00:19:15](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1155s)

- **Addresses:** 1

- **Answer:** Andrew notes that while many video autoencoders use causality, their specific implementation is not causal, allowing for independent encoding of frames.



**Answer status:** Fully answered



2. Clarification on Sigma Min Hyperparameter
**Question**




- **Speaker:** Audience member

- **Start:** [00:32:34](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1954s)

- **End:** [00:32:51](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1971s)

- **Question:** Does the sigma min hyperparameter in your flow matching process ensure diversity in the generated output for the same query?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:32:51](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1971s)

- **End:** [00:33:04](https://www.youtube.com/watch?v=YGHF8_tf--g&t=1984s)

- **Addresses:** 2

- **Answer:** Andrew states that sigma min is a hyperparameter kept constant, but he clarifies that he cannot remember the specific detail of that hyperparameter off the top of his head at that moment.



**Answer status:** Partially answered



3. Algorithmic vs. Hardware Improvements
**Question**




- **Speaker:** Audience member

- **Start:** [00:33:57](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2037s)

- **End:** [00:34:09](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2049s)

- **Question:** Was the improvement between your 2022 and 2024 models driven by algorithmic advancements, hardware/GPU scaling, or both?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:34:09](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2049s)

- **End:** [00:37:12](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2232s)

- **Addresses:** 3

- **Answer:** Andrew explains that the progress was a combination of factors, primarily the shift toward scaling transformers (architecture unification), massive data curation/filtration, and the transition to flow matching as a more efficient objective.



**Answer status:** Fully answered



4. Retraining for Long-Tail Data
**Question**




- **Speaker:** Audience member

- **Start:** [00:40:21](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2421s)

- **End:** [00:40:29](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2429s)

- **Question:** Is there specific retraining you can perform to address the challenges of generating content from the wider, long-tail part of your dataset?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:40:35](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2435s)

- **End:** [00:40:51](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2451s)

- **Addresses:** 4

- **Answer:** Andrew explains that because their corpus is so large, most concepts in the long tail are eventually represented, minimizing the need for specific retraining, though the long tail remains a inherent challenge.



**Answer status:** Fully answered



5. Data Source Inquiry
**Question**




- **Speaker:** Audience member

- **Start:** [00:43:27](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2607s)

- **End:** [00:43:29](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2609s)

- **Question:** Where did you get the training data for this project?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:43:31](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2611s)

- **End:** [00:43:33](https://www.youtube.com/watch?v=YGHF8_tf--g&t=2613s)

- **Addresses:** 5

- **Answer:** The videos were entirely licensed videos by Meta.



**Answer status:** Fully answered



6. Architecture Inductive Bias vs. Scaling
**Question**




- **Speaker:** Audience member

- **Start:** [00:54:12](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3252s)

- **End:** [00:54:42](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3282s)

- **Question:** Some studies show U-Net architectures outperform transformers for robotics diffusion policies due to inductive bias and smoothing; what is your perspective on this in the context of visual generation?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:54:46](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3286s)

- **End:** [00:56:01](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3361s)

- **Addresses:** 6

- **Answer:** Andrew argues that while specialized architectures with inductive biases (like U-Nets) perform well at small scales, transformers are superior at large scales because they can learn those biases themselves given sufficient data and compute, and they are easier to scale.



**Answer status:** Fully answered



7. Applicability to 3D Generation
**Question**




- **Speaker:** Audience member

- **Start:** [00:56:03](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3363s)

- **End:** [00:56:08](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3368s)

- **Question:** Can this model and approach be used for 3D generation, such as for video games?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:56:11](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3371s)

- **End:** [00:56:59](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3419s)

- **Addresses:** 7

- **Answer:** Andrew confirms that the architecture is modality-independent; as long as the 3D data can be encoded into a sequence of tokens, the same transformer-based approach can theoretically be applied.



**Answer status:** Fully answered



8. Obstacles to Longer Video Generation
**Question**




- **Speaker:** Audience member

- **Start:** [00:57:06](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3426s)

- **End:** [00:57:22](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3442s)

- **Question:** 16 seconds seems to be the limit; what are the main obstacles to achieving real movie-length generation?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:57:25](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3445s)

- **End:** [00:58:30](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3510s)

- **Addresses:** 8

- **Answer:** Andrew identifies sequence length as the primary computational bottleneck; he suggests solutions like increasing encoder compression or using iterative temporal generation (generating chunks conditioned on previous ones) to achieve longer durations.



**Answer status:** Fully answered



9. Data Scarcity and Synthetic Data
**Question**




- **Speaker:** Audience member

- **Start:** [00:58:40](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3520s)

- **End:** [00:58:50](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3530s)

- **Question:** Meta has an abundance of data, but what happens if we run out of video data?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [00:58:56](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3536s)

- **End:** [00:59:46](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3586s)

- **Addresses:** 9

- **Answer:** Andrew suggests that the path forward lies in improving data filtration processes—moving from high-precision/low-recall pipelines to smarter, perhaps LLM-based approaches—to recover data that is currently being discarded.



**Answer status:** Fully answered



10. Academic Contribution to Video Generation
**Question**




- **Speaker:** Audience member

- **Start:** [00:59:54](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3594s)

- **End:** [1:00:03](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3603s)

- **Question:** How can academic researchers contribute to video generation without access to thousands of GPUs?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:00:06](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3606s)

- **End:** [1:01:03](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3663s)

- **Addresses:** 10

- **Answer:** Andrew acknowledges the difficulty of pre-training at scale but emphasizes that academic contributions (like the flow matching foundations) are crucial; he suggests focusing on learning objectives and post-training schemes as areas where small-scale research can have a major impact.



**Answer status:** Fully answered



11. Quality of Automatic Captions
**Question**




- **Speaker:** Audience member

- **Start:** [1:01:06](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3666s)

- **End:** [1:01:23](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3683s)

- **Question:** How do you ensure that the automatic captions generated by Llama 3 are high quality and complete?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:01:26](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3686s)

- **End:** [1:03:50](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3830s)

- **Addresses:** 11

- **Answer:** Andrew explains they put significant effort into training the captioner itself, but admits the captions aren't as good as human ones because video-conditioned models often struggle with long-form video, requiring sub-sampling of frames.



**Answer status:** Fully answered



12. Detailed Prompt Adherence
**Question**




- **Speaker:** Audience member

- **Start:** [1:04:21](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3861s)

- **End:** [1:04:40](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3880s)

- **Question:** How well does the model handle very detailed, sequential scripts as prompts, rather than just simple descriptions?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:04:42](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3882s)

- **End:** [1:05:08](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3908s)

- **Addresses:** 12

- **Answer:** Andrew says the model can perform sequential actions, but not always accurately, partly due to limitations in the captioning of the pre-training data.



**Answer status:** Fully answered



13. Hardcoding Physics Priors
**Question**




- **Speaker:** Audience member

- **Start:** [1:05:11](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3911s)

- **End:** [1:05:21](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3921s)

- **Question:** Could you hardcode physics and real-world common sense priors into the model to improve accuracy?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:05:28](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3928s)

- **End:** [1:06:33](https://www.youtube.com/watch?v=YGHF8_tf--g&t=3993s)

- **Addresses:** 13

- **Answer:** Andrew notes this is the antithesis of their "scaling" approach, but agrees it's a cool research direction; he mentions training on video game data as a possible way to encode physics, though it remains a largely open question.



**Answer status:** Fully answered



14. Watermarking and Deepfakes
**Question**




- **Speaker:** Audience member

- **Start:** [1:06:40](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4000s)

- **End:** [1:06:49](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4009s)

- **Question:** Is there work being done on watermarking to deal with the malicious use of video generation?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:06:51](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4011s)

- **End:** [1:07:11](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4031s)

- **Addresses:** 14

- **Answer:** Andrew confirms that multiple groups, including DeepMind and a team at Meta, are working on watermarking and related safety measures.



**Answer status:** Fully answered



15. Role of GAN Discriminators
**Question**




- **Speaker:** Audience member

- **Start:** [1:07:20](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4040s)

- **End:** [1:07:31](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4051s)

- **Question:** Are GAN discriminators in the decoder still useful for temporal coherence, or does scale overcome the need for them?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:07:37](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4057s)

- **End:** [1:09:21](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4161s)

- **Addresses:** 15

- **Answer:** Andrew confirms they use GAN discriminators in the VAE decoder; he explains that these are not strictly for temporal consistency but rather to allow the decoder more flexibility in image reconstruction, which significantly improves the compression ratio.



**Answer status:** Fully answered



16. Dataset Poisoning
**Question**




- **Speaker:** Audience member

- **Start:** [1:09:24](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4164s)

- **End:** [1:09:44](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4184s)

- **Question:** Does training on synthetic data (data set poisoning) lead to issues?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:09:46](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4186s)

- **End:** [1:10:35](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4235s)

- **Addresses:** 16

- **Answer:** Andrew notes that while low-quality generated data is bad and should be filtered, training on high-quality generated samples is common in modern post-training and is not inherently problematic.



**Answer status:** Fully answered



17. Video Generation with Audio
**Question**




- **Speaker:** Audience member

- **Start:** [1:11:29](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4289s)

- **End:** [1:11:34](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4294s)

- **Question:** Do the generated videos come with audio?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:11:34](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4294s)

- **End:** [1:12:12](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4332s)

- **Addresses:** 17

- **Answer:** Andrew clarifies that the text-to-video model is separate from the audio model; they are two distinct models.



**Answer status:** Fully answered



18. Joint Generation of Audio and Video
**Question**




- **Speaker:** Audience member

- **Start:** [1:12:25](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4345s)

- **End:** [1:12:35](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4355s)

- **Question:** Why not generate audio and video at the same time?



**Answer**


**Response segment 1**




- **Speaker:** Andrew Brown (Presenter)

- **Start:** [1:12:38](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4358s)

- **End:** [1:13:21](https://www.youtube.com/watch?v=YGHF8_tf--g&t=4401s)

- **Addresses:** 18

- **Answer:** Andrew agrees it would be ideal, but cites the difficulty of obtaining high-quality video-audio paired data as the main reason they didn't do it for this project.



**Answer status:** Fully answered