Questions and Answers During the Video
1. Safety perturbation interpretation
**Question**




- **Speaker:** Audience member

- **Start:** [00:09:10](https://www.youtube.com/watch?v=u74gb_DCtzo&t=550s)

- **End:** [00:09:30](https://www.youtube.com/watch?v=u74gb_DCtzo&t=570s)

- **Question:** Does the safety perturbation occur in the latent space, and can these perturbations be translated back to interpretable tokens?



**Answer**


**Response segment 1**




- **Speaker:** Duen Horng (Polo) Chau

- **Start:** [00:09:30](https://www.youtube.com/watch?v=u74gb_DCtzo&t=570s)

- **End:** [00:09:55](https://www.youtube.com/watch?v=u74gb_DCtzo&t=595s)

- **Addresses:** The entire question.

- **Answer:** The perturbation happens in the latent space. They did not study how these translate back to the token space, but acknowledged it might be a good area for further research.



**Answer status:** Partially answered



2. Visualization scale alignment
**Question**




- **Speaker:** Audience member

- **Start:** [00:10:00](https://www.youtube.com/watch?v=u74gb_DCtzo&t=600s)

- **End:** [00:10:14](https://www.youtube.com/watch?v=u74gb_DCtzo&t=614s)

- **Question:** How do the magnitudes of the horizontal axes align between the safety and capability charts, and does the safety shock occur within a specific range?



**Answer**


**Response segment 1**




- **Speaker:** Duen Horng (Polo) Chau

- **Start:** [00:10:15](https://www.youtube.com/watch?v=u74gb_DCtzo&t=615s)

- **End:** [00:10:58](https://www.youtube.com/watch?v=u74gb_DCtzo&t=658s)

- **Addresses:** The entire question.

- **Answer:** They are primarily interested in the shape of the basin, which remains consistent regardless of how the axes are aligned. The sudden drop to an unsafe state persists regardless of the unit scale.



**Answer status:** Fully answered



3. Image segmentation comparison
**Question**




- **Speaker:** Audience member

- **Start:** [00:36:34](https://www.youtube.com/watch?v=u74gb_DCtzo&t=2194s)

- **End:** [00:36:41](https://www.youtube.com/watch?v=u74gb_DCtzo&t=2201s)

- **Question:** Have you compared the concept attention method with standard image segmentation techniques?



**Answer**


**Response segment 1**




- **Speaker:** Duen Horng (Polo) Chau

- **Start:** [00:36:41](https://www.youtube.com/watch?v=u74gb_DCtzo&t=2201s)

- **End:** [00:37:14](https://www.youtube.com/watch?v=u74gb_DCtzo&t=2234s)

- **Addresses:** The entire question.

- **Answer:** Yes, they have compared it. Standard segmentation techniques that require training can outperform their method; however, in a zero-shot scenario with extremely low overhead, their method performs better.



**Answer status:** Fully answered



4. LLM attribution mechanism
**Question**




- **Speaker:** Audience member

- **Start:** [00:51:45](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3105s)

- **End:** [00:52:08](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3128s)

- **Question:** Is the LLM attribution causal, based on retrieval, or based on matching?



**Answer**


**Response segment 1**




- **Speaker:** Duen Horng (Polo) Chau

- **Start:** [00:52:09](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3129s)

- **End:** [00:52:40](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3160s)

- **Addresses:** The entire question.

- **Answer:** It is not purely causal or retrieval-based. The algorithm performs a pass through the training data to determine which points most affect the generation, effectively looking at how changes in the data affect the model's loss and output.



**Answer status:** Fully answered



5. Staying safe out of the basin
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:05](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3185s)

- **End:** [00:53:24](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3204s)

- **Question:** Is there a way to stay safe and avoid falling into these safety basins during fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Duen Horng (Polo) Chau

- **Start:** [00:53:25](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3205s)

- **End:** [00:54:52](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3292s)

- **Addresses:** The entire question.

- **Answer:** They did not study how to widen the basin. The best current approach is to focus on the training data quality itself to prevent problematic issues, as guardrail coverage remains incomplete.



**Answer status:** Fully answered



6. Feedback patterns in AI education
**Question**




- **Speaker:** Audience member

- **Start:** [00:54:54](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3294s)

- **End:** [00:55:36](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3336s)

- **Question:** Have you observed shared feedback patterns regarding where students get stuck when using your AI explainer tools, and what are the limitations of these techniques?



**Answer**


**Response segment 1**




- **Speaker:** Duen Horng (Polo) Chau

- **Start:** [00:55:37](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3337s)

- **End:** [00:58:20](https://www.youtube.com/watch?v=u74gb_DCtzo&t=3500s)

- **Addresses:** The entire question.

- **Answer:** They identified a design pattern of providing an overview first to anchor the user. They noted that specific challenges vary, such as the need to visualize text tokens in Transformer Explainer versus image data in other tools. They are still working to generalize these patterns and automate the tool-building process.



**Answer status:** Fully answered