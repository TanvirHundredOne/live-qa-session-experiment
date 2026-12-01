Questions and Answers During the Video
1. Why CLIP generalizes better than ImageNet
**Question**




- **Speaker:** Ranjay Krishna (Presenter)

- **Start:** [00:15:38](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=938s)

- **End:** [00:15:43](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=943s)

- **Question:** Why do you think CLIP generalizes a lot better than training on ImageNet?



**Answer**


**Response segment 1**




- **Speaker:** Ranjay Krishna (Presenter)

- **Start:** [00:15:44](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=944s)

- **End:** [00:16:30](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=990s)

- **Addresses:** The question posed to the class.

- **Answer:** The presenter paraphrases audience responses, noting that internet text contains broader structural information (shape, color) beyond simple category labels, providing richer supervision. Additionally, the massive scale of internet data (millions/billions of pairs) compared to ImageNet (1.3 million images) makes adaptation easier.



**Answer status:** Fully answered



2. Using Flamingo with multiple images
**Question**




- **Speaker:** Ranjay Krishna (Presenter)

- **Start:** [00:39:57](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2397s)

- **End:** [00:40:10](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2410s)

- **Question:** Is it true that for few-shot learning you give it some examples and ask it what the new thing should be, while throwing away the in-context examples would make it zero-shot learning?



**Answer**


**Response segment 1**




- **Speaker:** Ranjay Krishna (Presenter)

- **Start:** [00:40:10](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2410s)

- **End:** [00:40:48](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=2448s)

- **Addresses:** Clarification on the Flamingo architecture and in-context learning.

- **Answer:** The presenter clarifies that they are not concatenating the inputs in the same way as a standard language model; instead, they use a perceiver sampler to pass image tokens into every layer of the Large Language Model. Only text is concatenated. He confirms that providing in-context examples allows for few-shot learning, and removing them results in zero-shot behavior. He also notes that behind the scenes, the model is cached for ongoing dialogue.



**Answer status:** Fully answered



3. Handling variable image resolutions
**Question**




- **Speaker:** Audience Member

- **Start:** [00:53:29](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3209s)

- **End:** [00:53:40](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3220s)

- **Question:** Would these models be able to point if you were always changing the resolution of the image to be a fixed resolution?



**Answer**


**Response segment 1**




- **Speaker:** Ranjay Krishna (Presenter)

- **Start:** [00:53:40](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3220s)

- **End:** [00:54:06](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=3246s)

- **Addresses:** Handling input resolution in vision models.

- **Answer:** Modern models can adapt to any resolution using mechanisms like FlexViT, which allow for variable size image inputs. The model's position embeddings adjust based on the image size, allowing the models to generalize well.



**Answer status:** Fully answered



4. Building new tools for new capabilities
**Question**




- **Speaker:** Audience Member

- **Start:** [01:09:14](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=4154s)

- **End:** [01:09:23](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=4163s)

- **Question:** Is it possible for these models to build new tools when a capability requires a tool that it doesn't have?



**Answer**


**Response segment 1**




- **Speaker:** Ranjay Krishna (Presenter)

- **Start:** [01:09:23](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=4163s)

- **End:** [01:09:54](https://www.youtube.com/watch?v=mQOK0Mfyrkk&t=4194s)

- **Addresses:** Future-proofing and self-improving systems.

- **Answer:** Yes, it is possible. The presenter mentions preliminary experiments where, if a desired capability is requested, a system can be built to automatically collect training data and create a specific tool for that use case.



**Answer status:** Fully answered