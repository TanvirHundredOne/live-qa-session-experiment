Questions and Answers During the Video
1. Research Question on NeuroAI
**Question**




- **Speaker:** Lisa (Presenter)

- **Start:** [00:03:56](https://www.youtube.com/watch?v=SAEIkqkHp88&t=236s)

- **End:** [00:04:12](https://www.youtube.com/watch?v=SAEIkqkHp88&t=252s)

- **Question:** Can we actually exploit the specific data structure or the specific structure in general of neuroscience experiments to create low-dimensional visualizations specific for neuroscience data?



**Answer**


**Response segment 1**




- **Speaker:** Lisa (Presenter)

- **Start:** [00:06:26](https://www.youtube.com/watch?v=SAEIkqkHp88&t=386s)

- **End:** [00:10:35](https://www.youtube.com/watch?v=SAEIkqkHp88&t=635s)

- **Addresses:** 1

- **Answer:** Yes, by developing the TRACE (Time Series Representation Analysis through Contrastive Embeddings) framework. This approach uses the statistical structure of multi-trial neural data—specifically by computing the mean across subsets of trials—as a novel data augmentation technique. This allows the model to map neural responses into distinct clusters in a low-dimensional embedding space, which correspond to functional cell types.



**Answer status:** Fully answered



2. Temporal Dimensionality in Neural Networks
**Question**




- **Speaker:** Audience member

- **Start:** [00:15:02](https://www.youtube.com/watch?v=SAEIkqkHp88&t=902s)

- **End:** [00:15:27](https://www.youtube.com/watch?v=SAEIkqkHp88&t=927s)

- **Question:** When you take this into the deep neural network, do you actually learn the time dimensionality itself, or do you not learn it because you compress that using the mean?



**Answer**


**Response segment 1**




- **Speaker:** Lisa (Presenter)

- **Start:** [00:15:28](https://www.youtube.com/watch?v=SAEIkqkHp88&t=928s)

- **End:** [00:15:56](https://www.youtube.com/watch?v=SAEIkqkHp88&t=956s)

- **Addresses:** 2

- **Answer:** The input dimensions correspond to the number of time points in the series. The network treats every time point as a feature, and then compresses that information into the desired output dimensions (e.g., two or three).



**Answer status:** Fully answered



3. Data Frequency Confirmation
**Question**




- **Speaker:** Audience member

- **Start:** [00:16:03](https://www.youtube.com/watch?v=SAEIkqkHp88&t=963s)

- **End:** [00:16:21](https://www.youtube.com/watch?v=SAEIkqkHp88&t=981s)

- **Question:** Usually time series data have a standard frequency. I want to confirm if the frequency of the data is 2 milliseconds.



**Answer**


**Response segment 1**




- **Speaker:** Lisa (Presenter)

- **Start:** [00:16:21](https://www.youtube.com/watch?v=SAEIkqkHp88&t=981s)

- **End:** [00:16:53](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1013s)

- **Addresses:** 3

- **Answer:** The frequency depends on the specific dataset; for the dataset discussed, it was 0.03 seconds. There is a lower bound dictated by the neurons' response to the stimulus, but it can be lower if the response is a step function.



**Answer status:** Fully answered



4. Handling Missing Data
**Question**




- **Speaker:** Audience member

- **Start:** [00:17:07](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1027s)

- **End:** [00:17:30](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1050s)

- **Question:** Is there a chance that you don't get one sample (like a missing value)? Do you fix it before calculating the mean, or do you skip it?



**Answer**


**Response segment 1**




- **Speaker:** Lisa (Presenter)

- **Start:** [00:17:30](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1050s)

- **End:** [00:18:17](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1097s)

- **Addresses:** 4

- **Answer:** In their case, with standard microscope recording, this did not happen. However, the method is robust; you can calculate the mean even with missing values, or exclude a neuron/scan if there are too many missing points. Using other trials to inform the mean is a powerful aspect of this contrastive approach compared to methods requiring artificial noise injection.



**Answer status:** Fully answered