Questions and Answers During the Video
1. Single Objective for All V&L Tasks?
**Question**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [00:08:25](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=505s)

- **End:** [00:08:33](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=513s)

- **Question:** Can we tackle all vision and language tasks with a single objective?



**Answer**


**Response segment 1**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [00:08:34](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=514s)

- **End:** [00:10:48](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=648s)

- **Addresses:** The question about using a single objective for diverse tasks.

- **Answer:** The presenter introduces VL-T5, which frames various multimodal tasks (visual question answering, image captioning, grounded QA, translation) as a conditional text generation task, allowing a single unified model architecture to handle them.



**Answer status:** Fully answered



2. Using Masked Audio for Compression?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:00:06](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3606s)

- **End:** [01:00:20](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3620s)

- **Question:** Could the technique of masking parts of audio spectrograms, as done in TVT, be useful for compressing videos, or is the inference cost too high?



**Answer**


**Response segment 1**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [01:00:36](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3636s)

- **End:** [01:02:13](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3733s)

- **Addresses:** The feasibility of using masked multimodal representations for video compression.

- **Answer:** The presenter notes that traditional video compression often uses audio to identify important transitions, suggesting their joint generative model might implicitly learn similar importance weights, though whether it is practical for direct compression is an empirical question requiring further study.



**Answer status:** Partially answered



3. Preservation of Formats in Codi?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:02:29](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3749s)

- **End:** [01:02:40](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3760s)

- **Question:** Are the formats of video and audio preserved in the Codi any-to-any generation process, and what about the quality?



**Answer**


**Response segment 1**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [01:02:52](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3772s)

- **End:** [01:04:15](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3855s)

- **Addresses:** Format preservation and quality trade-offs in generative models.

- **Answer:** The presenter explains that since data is generated pixel-by-pixel, there is no "ground truth" to preserve in the traditional sense. Quality trade-offs are inherent to the latent mixing process, but training modality-specific diffusion models independently first and using efficient scaling helps mitigate quality issues.



**Answer status:** Fully answered



4. How Large Are These Models?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:05:08](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3908s)

- **End:** [01:05:16](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3916s)

- **Question:** How large are these models in practice, like Codi, in terms of parameters, and how long does it take to train them?



**Answer**


**Response segment 1**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [01:05:19](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3919s)

- **End:** [01:05:48](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=3948s)

- **Addresses:** Model scale and training duration.

- **Answer:** The model was developed at a medium scale (industry collaboration), likely using around 32 to 64 GPUs, and typically required about a week to train.



**Answer status:** Fully answered



5. Does the Planning Approach Scale?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:08:08](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4088s)

- **End:** [01:08:31](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4111s)

- **Question:** Does the planning or layout-based pipeline for generation scale to more complex learning, given that it seems to go against the idea of learning only from data?



**Answer**


**Response segment 1**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [01:10:39](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4239s)

- **End:** [01:10:58](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4258s)

- **Addresses:** Scalability of layout-based planning for generation.

- **Answer:** The presenter clarifies that models like VideoDirectorGPT are trained only on single-scene videos and rely on the LLM's planning capabilities to compose long, consistent sequences, proving that compositional planning can work without needing massive long-video datasets.



**Answer status:** Fully answered



6. Thoughts on the Conference on Language Modeling (COLM)?
**Question**




- **Speaker:** Audience Member

- **Start:** [01:11:12](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4272s)

- **End:** [01:11:19](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4279s)

- **Question:** What are your thoughts and views about the new Conference on Language Modeling (COLM)?



**Answer**


**Response segment 1**




- **Speaker:** Dr. Mohit Bansal (Presenter)

- **Start:** [01:11:25](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4285s)

- **End:** [01:11:42](https://www.youtube.com/watch?v=GaqtcGrVqZU&t=4302s)

- **Addresses:** Viewpoint on the COLM conference.

- **Answer:** The presenter believes it is a good effort that follows the ICLR model, noting that more venues for research are always beneficial.



**Answer status:** Fully answered