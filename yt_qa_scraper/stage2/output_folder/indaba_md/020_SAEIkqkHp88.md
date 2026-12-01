Questions and Answers During the Video
1. NeuroAI research challenge
**Question**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:01:46](https://www.youtube.com/watch?v=SAEIkqkHp88&t=106s)

- **End:** [00:01:50](https://www.youtube.com/watch?v=SAEIkqkHp88&t=110s)

- **Question:** Where can AI come in and help us understand this data?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:01:52](https://www.youtube.com/watch?v=SAEIkqkHp88&t=112s)

- **End:** [00:03:56](https://www.youtube.com/watch?v=SAEIkqkHp88&t=236s)

- **Addresses:** 1

- **Answer:** AI can help by using visualization tools to create lower-dimensional spaces, allowing humans to interpret high-dimensional neuroscience data matrices.



**Answer status:** Fully answered



2. Exploiting neuroscience data structure
**Question**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:03:56](https://www.youtube.com/watch?v=SAEIkqkHp88&t=236s)

- **End:** [00:04:12](https://www.youtube.com/watch?v=SAEIkqkHp88&t=252s)

- **Question:** Can we actually exploit the specific data structure of neuroscience experiments to create low-dimensional visualizations specific for neuroscience data?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:06:26](https://www.youtube.com/watch?v=SAEIkqkHp88&t=386s)

- **End:** [00:10:35](https://www.youtube.com/watch?v=SAEIkqkHp88&t=635s)

- **Addresses:** 2

- **Answer:** Yes, by using TRACE (Time Series Representation Analysis through Contrastive Embeddings), which uses a novel data augmentation technique based on the mean across subsets of trials, the model can exploit the statistical structure of multi-trial neuroscience data.



**Answer status:** Fully answered



3. Deep learning time dimensionality
**Question**




- **Speaker:** Audience member

- **Start:** [00:15:06](https://www.youtube.com/watch?v=SAEIkqkHp88&t=906s)

- **End:** [00:15:27](https://www.youtube.com/watch?v=SAEIkqkHp88&t=927s)

- **Question:** When you take this into the deep neural network, do you actually learn the time dimensionality itself or is it you don't learn it because you compress that using the mean?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:15:27](https://www.youtube.com/watch?v=SAEIkqkHp88&t=927s)

- **End:** [00:15:57](https://www.youtube.com/watch?v=SAEIkqkHp88&t=957s)

- **Addresses:** 3

- **Answer:** The input dimensions are the number of time points in the time series; the network treats every time point as a feature and compresses that information into the desired output dimensions (e.g., 2 or 3).



**Answer status:** Fully answered



4. Time series frequency verification
**Question**




- **Speaker:** Audience member

- **Start:** [00:16:03](https://www.youtube.com/watch?v=SAEIkqkHp88&t=963s)

- **End:** [00:16:17](https://www.youtube.com/watch?v=SAEIkqkHp88&t=977s)

- **Question:** Usually time series data have like a standard frequency like it doesn't change. So if I'm wrong I want to confirm the frequency of the data is 2 milliseconds.



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:16:21](https://www.youtube.com/watch?v=SAEIkqkHp88&t=981s)

- **End:** [00:16:53](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1013s)

- **Addresses:** 4

- **Answer:** The frequency depends on the specific dataset; in this case, it was 0.03 seconds, though there is a lower bound based on the neurons' response properties to stimulus sweeps.



**Answer status:** Fully answered



5. Handling missing data in trial means
**Question**




- **Speaker:** Audience member

- **Start:** [00:16:53](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1013s)

- **End:** [00:17:19](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1039s)

- **Question:** Is there a chance that you don't get one sample, like a missing value; do you fix it and then you calculate the mean or you just skip it?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Lisa)

- **Start:** [00:17:30](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1050s)

- **End:** [00:18:18](https://www.youtube.com/watch?v=SAEIkqkHp88&t=1098s)

- **Addresses:** 5

- **Answer:** In the primary dataset, this did not happen because the microscope recorded at a determined frequency. However, you can calculate the mean even with missing values, and the method is powerful because other trials provide the data points needed to represent that moment.



**Answer status:** Fully answered