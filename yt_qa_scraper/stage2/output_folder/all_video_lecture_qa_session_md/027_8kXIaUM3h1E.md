Questions and Answers During the Video
1. Interaction between cross-attention and layer norm
**Question**




- **Speaker:** Audience member

- **Start:** [00:20:00](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1200s)

- **End:** [00:20:17](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1217s)

- **Question:** Can cross-attention and layer norm be used interchangeably, or can one be used as a reference to the other, specifically regarding whether a linear layer can be used in the layer norm context?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [00:20:17](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1217s)

- **End:** [00:21:03](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1263s)

- **Addresses:** 1

- **Answer:** Yes, you can technically use them interchangeably. You can perform arbitrary functions in the layer norm shift and scale parameters. The critical constraints are parameter efficiency, empirical performance, and having a principled reason for the chosen approach, which is often missing in many models that simply adopt what works empirically.



**Answer status:** Fully answered



2. Importance of transformers in cancer research
**Question**




- **Speaker:** Audience member

- **Start:** [00:21:06](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1266s)

- **End:** [00:21:31](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1291s)

- **Question:** At a high conceptual level, why are transformers important for cancer research, particularly in terms of combining different modalities like patient biopsies (images) and text descriptions?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [00:21:31](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1291s)

- **End:** [00:22:33](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=1353s)

- **Addresses:** 2

- **Answer:** Transformers are important because they are easier to scale and empirically scale better than other architectures when data and tasks are formatted properly. Not all data modalities fit other architectures, but transformers are well-suited for both image-like and text-like data. Finally, transformers provide an excellent substrate for multimodal learning by allowing various measurements to be merged in a flexible "token soup."



**Answer status:** Fully answered



3. Data sufficiency and synthetic augmentation
**Question**




- **Speaker:** Audience member

- **Start:** [00:41:26](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2486s)

- **End:** [00:41:43](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2503s)

- **Question:** Is 8,000 patients worth of data enough for your models, or do you need more? Could you augment this with synthetic data?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [00:41:43](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2503s)

- **End:** [00:42:25](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2545s)

- **Addresses:** 3

- **Answer:** It might be enough if you stay within a single indication like non-small cell lung cancer, but expanding to more indications and organs can improve generalizability. We are actively collecting more data. Regarding synthetic data, while there are ways to generate it, learning directly from it might not necessarily improve performance over using models trained on real, high-quality data.



**Answer status:** Partially answered



4. Predicting transcriptomics for cancer vs. non-cancer cells
**Question**




- **Speaker:** Online audience member (read by moderator)

- **Start:** [00:45:42](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2742s)

- **End:** [00:45:47](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2747s)

- **Question:** Are you only predicting the transcriptomics of non-cancer cells?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [00:45:47](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2747s)

- **End:** [00:45:56](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=2756s)

- **Addresses:** 4

- **Answer:** No, the model predicts transcriptomics for every cell, including immune cells, tumor cells, fibroblasts, and normal cells.



**Answer status:** Fully answered



5. Integrating additional data layers
**Question**




- **Speaker:** Audience member

- **Start:** [01:00:28](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3628s)

- **End:** [01:00:42](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3642s)

- **Question:** Is there any way to capture other data sets, such as exomes, as additional layers in the early experimentation phase to add value?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [01:00:42](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3642s)

- **End:** [01:01:34](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3694s)

- **Addresses:** 5

- **Answer:** Most forms of data can be easily integrated into these frameworks. The main question is whether doing so empirically helps make better predictions. We are in a research phase where we can experiment quickly. This work may also be upstream of other tools, like AlphaFold, where we first identify a favorable biological state and then require other methods to determine the pharmacological path to reach it.



**Answer status:** Fully answered



6. Business model and drug discovery process
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:28](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3808s)

- **End:** [01:03:36](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3816s)

- **Question:** Is Noetik just a model company, or do you outsource drug discovery, or how does that work?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [01:03:36](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3816s)

- **End:** [01:03:48](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3828s)

- **Addresses:** 6

- **Answer:** Noetik is effectively as "full stack" as it gets. We generate our own data in-house, perform machine learning in-house, and have biologists and immunologists in-house.



**Answer status:** Fully answered



7. Prioritizing simulation scenarios
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:57](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3957s)

- **End:** [01:06:06](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3966s)

- **Question:** Given the many scenarios of simulations you could test, how do you narrow it down to prioritize which one to test first?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [01:06:06](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=3966s)

- **End:** [01:07:27](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4047s)

- **Addresses:** 7

- **Answer:** We rely on subject matter experts who have hypotheses about how tumors evade the immune system and know which treatments to test. Additionally, we are looking into whether AI scientist agents (LLMs) can help propose or decide on the next experiment to run, potentially creating a closed-loop system.



**Answer status:** Fully answered



8. Thoughts on cancer prevention
**Question**




- **Speaker:** Audience member

- **Start:** [01:07:31](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4051s)

- **End:** [01:07:44](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4064s)

- **Question:** Do you have any thoughts on cancer prevention, like vaccines?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [01:07:44](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4064s)

- **End:** [01:08:31](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4111s)

- **Addresses:** 8

- **Answer:** It's difficult because there is a lack of healthy data to analyze. If there were a standard clinical procedure to biopsy asymptomatic patients, we could fit them into our framework, but currently, we are limited. However, as data acquisition becomes cheaper and broader, it might be possible to use our models to identify at-risk patients based on their H&E profiles.



**Answer status:** Fully answered



9. Autonomous scientific discovery
**Question**




- **Speaker:** Audience member

- **Start:** [01:08:34](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4114s)

- **End:** [01:09:23](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4163s)

- **Question:** Following up on agents and scientific discovery, how can we potentially run a billion experiments autonomously to find cures?



**Answer**


**Response segment 1**




- **Speaker:** Eshed Margalit

- **Start:** [01:09:23](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4163s)

- **End:** [01:10:13](https://www.youtube.com/watch?v=8kXIaUM3h1E&t=4213s)

- **Addresses:** 9

- **Answer:** I am not sure that speed and scale are currently the bottleneck for these simulations. I haven't yet seen an AI agent generate a brilliant experiment that our scientists hadn't already thought of, though I remain optimistic. We are moving toward integrating tools that allow agents to suggest experiments, which we would likely then validate in models like mice.



**Answer status:** Fully answered