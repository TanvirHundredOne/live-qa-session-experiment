Questions and Answers During the Video
1. Caveats of Selective State Space Models in Language Modeling
**Question**




- **Speaker:** Audience member

- **Start:** [00:18:06](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=1086s)

- **End:** [00:18:20](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=1100s)

- **Question:** Since you mentioned that you can use selective state spaces for language modeling with some caveats, I was just curious if you can elaborate a little bit more on the caveats that you had.



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [00:18:23](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=1103s)

- **End:** [00:19:28](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=1168s)

- **Addresses:** Caveats of selective SSMs for language modeling.

- **Answer:** The primary metric for language modeling has been perplexity (next-token prediction), which correlates well with general capabilities. However, with the emergence of alternatives to Transformers, it's become clear that perplexity might be a coarse-grained metric. There are nuanced trade-offs on specific downstream tasks where these models might be better than Transformers in some areas and worse in others, though on average, they perform very well.



**Answer status:** Fully answered



2. Initial Conditions of State Space Models
**Question**




- **Speaker:** Audience member

- **Start:** [00:38:30](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=2310s)

- **End:** [00:38:46](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=2326s)

- **Question:** What's the initial conditions for the state space model? Can you clarify? You have a continuous time dynamical system, I'm wondering what's the initial conditions of the system are.



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [00:38:48](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=2328s)

- **End:** [00:40:45](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=2445s)

- **Addresses:** Clarification on initial conditions for SSMs.

- **Answer:** In deep learning, we don't treat these as modeling a physical process, so there is no "ground truth" initial state. By default, we assume the initial hidden state is all zeros. While you could technically learn this initial state or choose others, in practice, it has not been observed to make a difference in performance. We simply view the model as a parameterized map from input to output, and we train this function using backpropagation.



**Answer status:** Fully answered



3. Stability and Hyperparameter Sensitivity of SSMs
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:03](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=3903s)

- **End:** [01:05:16](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=3916s)

- **Question:** High level, how easy is it to train these models? Do you mean computationally or like hyperparameters, stability, these things?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [01:05:16](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=3916s)

- **End:** [01:06:21](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=3981s)

- **Addresses:** Ease of training, hyperparameter sensitivity, and stability of SSMs.

- **Answer:** While there are always challenges at larger scales, we have not found fundamental issues training these models at the scales we tested. They generally work out of the box on domains like DNA. People scaling them even larger have encountered stability issues, but there are techniques to address this. In terms of hyperparameters, they are not particularly sensitive, and what works for a Transformer usually works well for these models.



**Answer status:** Fully answered



4. Application to Time Series Forecasting
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:26](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=3986s)

- **End:** [01:06:36](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=3996s)

- **Question:** Maybe more on the side of using this for time series forecasting; have you done it and what have you done, like what do you see in terms of performance?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [01:06:48](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4008s)

- **End:** [01:07:54](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4074s)

- **Addresses:** Performance and feasibility of SSMs for time series forecasting.

- **Answer:** We have tried applying them to time series forecasting in earlier versions, and while we seemed to see better performance, it is hard to be conclusive. Time series is a tricky domain with different difficulties (like overfitting and domain generalization) compared to language modeling, where data is virtually unlimited. If the time series is sampled at a very fine-grained, continuous level, I believe these models would be a natural choice.



**Answer status:** Fully answered



5. Handling Higher Dimensionality Inputs
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:40](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4000s)

- **End:** [01:06:45](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4005s)

- **Question:** Okay X can be any dimension; you show one dimension but can be any dimension, right?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [01:07:58](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4078s)

- **End:** [01:09:00](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4140s)

- **Addresses:** Dealing with higher dimensional data in SSMs.

- **Answer:** Yes, you can do something straightforward: apply the sequence model to each dimension or channel of the data independently, and then use a separate module, like a feed-forward network or MLP, to mix across the channels. This is essentially the same technique as depthwise convolutions in CNN literature.



**Answer status:** Fully answered



6. Robustness to Noise Perturbations
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:01](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4141s)

- **End:** [01:09:34](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4174s)

- **Question:** Maybe I'm thinking on the audio, you're using it to predict the next or generate the next second, and you turn on an audio and you got your model, and let's say now we introduce some perturbation or some noise; how does it affect the generate good quality data? I don't know.



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [01:09:34](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4174s)

- **End:** [01:10:07](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4207s)

- **Addresses:** Sensitivity to noise in sequence modeling.

- **Answer:** I have not investigated this personally. This is a general question regarding sequence models as a whole rather than these specific models. Most people just assume the data is high quality, and I don't know if these models are more or less sensitive to noise than other architectures.



**Answer status:** Fully answered



7. Data Efficiency of SSMs
**Question**




- **Speaker:** Audience member

- **Start:** [01:15:02](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4502s)

- **End:** [01:15:23](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4523s)

- **Question:** What is your like experience in terms of like data efficiency with these models? Like do you have any experience with like if they can have less data requirements or similar to?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [01:15:28](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4528s)

- **End:** [01:17:11](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4631s)

- **Addresses:** Data efficiency of SSMs compared to other models.

- **Answer:** This is a tricky question that involves disentangling data efficiency from computational efficiency. In smaller-scale, data-limited domains, choosing the right model for the data (e.g., a continuous model for continuous data) can show dramatic improvements. In language modeling regimes where data is unlimited, they are generally comparable to Transformers. Currently, the prevailing viewpoint is that compute efficiency (flops) matters more than data efficiency in large-scale pre-training.



**Answer status:** Fully answered



8. Revisiting Hardware Paradigms
**Question**




- **Speaker:** Audience member

- **Start:** [01:17:37](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4657s)

- **End:** [01:18:08](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4688s)

- **Question:** I'll bring this back to your panel discussion where you mentioned that you like to do things from first principles, and it sounds like there's a very large hack going on to make this work on GPUs. Are you revisiting the hardware question where you're using like analog paradigms versus digital paradigms?



**Answer**


**Response segment 1**




- **Speaker:** Albert Gu (Presenter)

- **Start:** [01:18:10](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4690s)

- **End:** [01:18:31](https://www.youtube.com/watch?v=WC9tqkCpq4s&t=4711s)

- **Addresses:** Hardware paradigms (analog vs digital) and GPU utilization.

- **Answer:** Most of my concern with developing this line of work was the modeling question and the fundamental theory, whereas getting them to run on hardware efficiently is an entirely separate question.



**Answer status:** Fully answered