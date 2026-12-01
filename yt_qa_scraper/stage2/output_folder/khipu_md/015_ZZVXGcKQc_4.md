Questions and Answers During the Video
1. Contrastive Learning and Similar Images
**Question**




- **Speaker:** Audience member

- **Start:** [01:14:06](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4446s)

- **End:** [01:14:38](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4478s)

- **Question:** In contrastive learning, when doing data augmentation, you get different images that you want to be close, but what happens if there is a very similar image in the dataset that is not the original one and you are trying to keep that away? Is that something that has an effect in large datasets or it doesn't matter?



**Answer**


**Response segment 1**




- **Speaker:** Leo Sampaio

- **Start:** [01:14:39](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4479s)

- **End:** [01:15:22](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4522s)

- **Addresses:** Explains the intent of self-supervised learning for well-distributed representations and mentions "SupCon" (Supervised Contrastive Learning) as an approach for class-based contrastive learning.

- **Answer:** The goal of self-supervised learning is to generate model weights and representations that are well-distributed in space, making fine-tuning easier. Additionally, contrastive learning can be used in a supervised setting, such as in the "SupCon" paper, where images from the same class are pulled together.



**Answer status:** Fully answered



2. Multi-Head Attention Dimensions
**Question**




- **Speaker:** Audience member

- **Start:** [01:15:27](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4527s)

- **End:** [01:15:55](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4555s)

- **Question:** In multi-head attention, you said that the different heads split the dimensions; is that common for NLP (Natural Language Processing) Transformers too, or is this something for [vision Transformers]?



**Answer**


**Response segment 1**




- **Speaker:** Leo Sampaio

- **Start:** [01:15:56](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4556s)

- **End:** [01:16:29](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4589s)

- **Addresses:** Confirmation that splitting dimensions across heads is standard practice in both NLP and Vision Transformers to save computation.

- **Answer:** It is common practice in NLP Transformers as well. For example, if you have a 256-dimensional vector and four heads, you divide the dimension by four to save computation while retaining the benefits of multi-head attention.



**Answer status:** Fully answered



3. Experience with Non-Image Data
**Question**




- **Speaker:** Audience member

- **Start:** [01:16:30](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4590s)

- **End:** [01:16:47](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4607s)

- **Question:** Have you ever worked with data that doesn't have to do with images by any chance, or have you worked only with images?



**Answer**


**Response segment 1**




- **Speaker:** Leo Sampaio

- **Start:** [01:16:47](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4607s)

- **End:** [01:17:21](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4641s)

- **Addresses:** Working with sketches/time series.

- **Answer:** I have worked a little bit with time series, specifically sketches, which can be interpreted as a time series of strokes. However, I found that sketches are often better represented using vision pipelines rather than vector-based pipelines.



**Answer status:** Fully answered



4. Time Series and Positional Encoding
**Question**




- **Speaker:** Audience member

- **Start:** [01:17:22](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4642s)

- **End:** [01:21:04](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4864s)

- **Question:** I work with time series and Transformers, and I was wondering if you could go back to what you mentioned about Transformers not working for images and using convolution... I'm struggling with the fact that the measurement is relevant but also the moment of measurement is relevant. Could you give me your input on this?



**Answer**


**Response segment 1**




- **Speaker:** Leo Sampaio

- **Start:** [01:21:04](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4864s)

- **End:** [01:21:54](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=4914s)

- **Addresses:** Advice on modifying positional encoding for time series.

- **Answer:** You might need to change how positional encoding works in your network. If you have repeating moments, you could use the same positional encoding for those moments. You can use traditional sine and cosine positional encodings with a trick to repeat frequencies, or use learnable positional encodings.



**Answer status:** Fully answered



5. Link Prediction Assumptions
**Question**




- **Speaker:** Audience member

- **Start:** [03:27:46](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=12466s)

- **End:** [03:27:56](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=12476s)

- **Question:** I wanted to ask what are the assumptions for the link prediction problem that you mentioned at the beginning; can you comment a little bit about that problem and how we set it up?



**Answer**


**Response segment 1**




- **Speaker:** Peter

- **Start:** [03:27:56](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=12476s)

- **End:** [03:28:34](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=12514s)

- **Addresses:** Clarification on link prediction assumptions.

- **Answer:** The simplified picture showed taking features of two nodes and predicting a 0 or 1 label, but in reality, you must be careful depending on the Graph Neural Network (GNN) class used, particularly regarding equivariance and ensuring that information from different parts of the graph does not cause issues.



**Answer status:** Partially answered



6. Diffusion Models for Text Generation
**Question**




- **Speaker:** Audience member

- **Start:** [06:16:49](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=22609s)

- **End:** [06:17:21](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=22641s)

- **Question:** Recently there's been a lot of work using diffusion models for text generation... I was wondering what your thoughts are about that?



**Answer**


**Response segment 1**




- **Speaker:** Presenter

- **Start:** [06:19:21](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=22761s)

- **End:** [06:20:45](https://www.youtube.com/watch?v=ZZVXGcKQc_4&t=22845s)

- **Addresses:** Using synthetic images as regularizers.

- **Answer:** The response addresses the use of synthetic data as a way to regularize and augment datasets in non-safety-critical domains, rather than addressing the specific query about diffusion models for text generation.



**Answer status:** No answer found