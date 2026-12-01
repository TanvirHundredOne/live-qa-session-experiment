Questions and Answers During the Video
1. Why care about multimodality?
**Question**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:02:48](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=168s)

- **End:** [00:02:51](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=171s)

- **Question:** Why do we care about multi-modality?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:02:52](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=172s)

- **End:** [00:04:06](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=246s)

- **Addresses:** 1

- **Answer:** Humans perceive the world through multiple modalities to synthesize information, the internet itself is inherently multimodal (e.g., Facebook), and using multiple modalities allows large language models to scale beyond text data constraints while gaining a better, more human-like understanding of concepts.



**Answer status:** Fully answered



2. Who has heard of bag of visual words?
**Question**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:09:43](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=583s)

- **End:** [00:09:44](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=584s)

- **Question:** Who has heard of bag of visual words?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:09:48](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=588s)

- **End:** [00:09:50](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=590s)

- **Addresses:** 2

- **Answer:** The audience responded with very few people raising their hands.



**Answer status:** Fully answered



3. Who here has heard of GANs?
**Question**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:15:02](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=902s)

- **End:** [00:15:03](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=903s)

- **Question:** Who here is heard of GANs?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:15:06](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=906s)

- **End:** [00:15:10](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=910s)

- **Addresses:** 3

- **Answer:** The audience had a noticeably higher number of people familiar with this than the previous concept.



**Answer status:** Fully answered



4. How can we turn a BERT model into something multimodal?
**Question**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:29:16](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1756s)

- **End:** [00:29:17](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1757s)

- **Question:** How are you going to turn that BERT model into something multimodal?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:29:24](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1764s)

- **End:** [00:29:34](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1774s)

- **Addresses:** 4

- **Answer:** The audience member suggested taking Convolutional Neural Network features and concatenating them to the classifier token from BERT to perform classification tasks.



**Response segment 2**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:29:35](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1775s)

- **End:** [00:30:00](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1800s)

- **Addresses:** 4

- **Answer:** The presenter confirmed this is one approach and noted that others include using region features or plugging the features into the BERT model in various ways, such as in single-stream or dual-stream architectures.



**Answer status:** Fully answered



5. What does frozen weights mean?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:48:59](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2939s)

- **End:** [00:49:03](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2943s)

- **Question:** You mentioned a couple times like "frozen" person or what does that mean?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:49:04](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2944s)

- **End:** [00:49:40](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2980s)

- **Addresses:** 5

- **Answer:** It means we are not updating the weights of those layers during training. Even if we calculate gradients during a forward pass, those specific weights never change, which prevents the model from drifting too far and destroying previously learned representations.



**Answer status:** Fully answered



6. What actual challenges in understanding video content?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:52:54](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3174s)

- **End:** [00:53:07](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3187s)

- **Question:** So really we want to understand the content for a video so what actual challenges you might see, what improvements we can make to that?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:53:09](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3189s)

- **End:** [00:53:46](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3226s)

- **Addresses:** 6

- **Answer:** You can use attention masks to look at videos and track objects, but a key challenge is that many frames in a video are redundant. Often, you can simply sub-sample images from the video to solve the task, which is less complex than processing the full video stream.



**Answer status:** Fully answered



7. How to check if models rely on image content?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:53:52](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3232s)

- **End:** [00:55:10](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3310s)

- **Question:** These multi-modal models when, um, you only provide let's say you only provide a single source of media to the system, so only text or only vision? How do you check if they are actually using both modalities?



**Answer**


**Response segment 1**




- **Speaker:** Douwe Kiela (Presenter)

- **Start:** [00:55:27](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3327s)

- **End:** [00:58:24](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3504s)

- **Addresses:** 7

- **Answer:** The speaker discussed the need for datasets designed specifically to require multimodal reasoning. He highlighted that early visual question answering datasets were flawed because models could answer many questions without looking at the image (e.g., guessing "two" for counting questions). He emphasized that good benchmark design is a skill and shared examples like the "Hateful Memes" dataset or "GQA" which were constructed specifically to ensure that failing to process both the image and the text leads to incorrect results.



**Answer status:** Fully answered