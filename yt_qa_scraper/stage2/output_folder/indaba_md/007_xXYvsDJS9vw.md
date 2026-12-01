Questions and Answers During the Video
1. What kinds of claims can you make based on model performance on the GPQA benchmark?
**Question**




- **Speaker:** Sanmi Koyejo

- **Start:** [00:05:27](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=327s)

- **End:** [00:05:35](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=335s)

- **Question:** What kinds of claims can you make based on an observation of model performance on this [GPQA] data set?



**Answer**


**Response segment 1**




- **Speaker:** Sanmi Koyejo

- **Start:** [00:05:46](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=346s)

- **End:** [00:06:40](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=400s)

- **Addresses:** N/A

- **Answer:** One claim is that the model can do a good job answering graduate level questions in biology, chemistry, and physics. A second, stronger claim is that the model has achieved graduate level reasoning. Claim one is more reasonable and better supported by the evidence of the benchmark result than claim two.



**Answer status:** Fully answered



2. In which part of the training process is synthetic data used?
**Question**




- **Speaker:** Ada Alhassan

- **Start:** [00:50:06](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=3006s)

- **End:** [00:50:35](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=3035s)

- **Question:** You mentioned using synthetic data and the result is different when developing another model using synthetic data plus original data. I want to know at which point do you use the data in the training? Is it the training point or the test point? And does it have an effect on which point in time you are training the data?



**Answer**


**Response segment 1**




- **Speaker:** Sanmi Koyejo

- **Start:** [00:50:59](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=3059s)

- **End:** [00:52:33](https://www.youtube.com/watch?v=xXYvsDJS9vw&t=3153s)

- **Addresses:** N/A

- **Answer:** In model collapse, we are mostly trying to understand training interventions. It is about what happens in the long-term, over many iterations of training models on synthetic outputs. If you use only synthetic data, behavior anchors to the biases of the original model. If you mix real and synthetic data, the real data provides regularization that causes the model to drift more slowly.



**Answer status:** Fully answered