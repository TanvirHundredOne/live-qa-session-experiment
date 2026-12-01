Questions and Answers During the Video
1. Clarification on adapter positioning
**Question**




- **Speaker:** Audience member

- **Start:** [00:41:02](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2462s)

- **End:** [00:41:39](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2499s)

- **Question:** The speaker asks if they correctly understood that while previous fine-tuning approaches froze sequence embedding layers and only tuned task-specific layers on top of BERT layers, the adapter approach instead places fine-tuned layers inside the encoder blocks.



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:41:42](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2502s)

- **End:** [00:43:10](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2590s)

- **Addresses:** Clarification on architecture

- **Answer:** The speaker confirms that in standard fine-tuning, all weights are tuned, whereas adapters involve adding and tuning only newly introduced, randomly initialized parameters while keeping all pre-trained weights (including word embeddings and transformer weights) frozen.



**Answer status:** Fully answered



2. Recommended training iterations
**Question**




- **Speaker:** Audience member

- **Start:** [00:43:10](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2590s)

- **End:** [00:43:22](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2602s)

- **Question:** How many iterations (epochs) are recommended for training an adapter model on a downstream task, and is this similar to standard transformer fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:43:23](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2603s)

- **End:** [00:44:50](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2690s)

- **Addresses:** Training recommendations

- **Answer:** It depends on the dataset size; for large datasets like Multi-NLI, it is similar (3-5 epochs). For small datasets, training adapters may require more update steps because the new parameters are randomly initialized. Higher learning rates are generally required for adapters compared to full fine-tuning.



**Answer status:** Fully answered



3. Impact of language similarity on performance
**Question**




- **Speaker:** Audience member

- **Start:** [00:44:56](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2696s)

- **End:** [00:45:22](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2722s)

- **Question:** Did geographical closeness, language relatedness, or typological similarity between high-resource and low-resource language pairs have an effect on performance in the MAD-X approach?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:45:27](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2727s)

- **End:** [00:46:12](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2772s)

- **Addresses:** Impact of linguistic similarity

- **Answer:** While not a focus of the original MAD-X paper, subsequent work has shown that transferring from a closely related language to the target language results in significantly better performance.



**Answer status:** Fully answered



4. Adapters for non-NLP tasks
**Question**




- **Speaker:** Audience member

- **Start:** [00:46:13](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2773s)

- **End:** [00:46:19](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2779s)

- **Question:** Is there any study on applying adapters to tasks outside of NLP?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:46:24](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2784s)

- **End:** [00:47:04](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2824s)

- **Addresses:** Generalization to other domains

- **Answer:** Yes, the core idea of adding new weights to pre-trained models originated in the vision domain (e.g., using adapters with CNNs), though the specific architectures differ from those used in transformers.



**Answer status:** Fully answered



5. Sequence-to-sequence task study
**Question**




- **Speaker:** Audience member (referenced by moderator)

- **Start:** [00:47:19](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2839s)

- **End:** [00:47:24](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2844s)

- **Question:** Was there a study on sequence-to-sequence tasks?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:47:25](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2845s)

- **End:** [00:48:38](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=2918s)

- **Addresses:** Sequence-to-sequence applications

- **Answer:** The speaker discusses adapter size trade-offs and the mechanism behind AdapterDrop, noting that AdapterDrop works by dropping layers in tasks where lower-layer linguistic nuances are less critical for the objective.



**Answer status:** Fully answered



6. Intuition on adapter performance
**Question**




- **Speaker:** Audience member

- **Start:** [00:50:39](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3039s)

- **End:** [00:50:50](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3050s)

- **Question:** Why does integrating adapters between transformer layers help the model better separate data into different classes compared to normal fine-tuning?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:51:33](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3093s)

- **End:** [00:53:14](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3194s)

- **Addresses:** Theoretical intuition

- **Answer:** Adapters act as a form of regularization because freezing the majority of the transformer weights prevents overfitting on the downstream task. It functions as a transformation of the model's inner workings to specialize it for the task.



**Answer status:** Fully answered



7. Motivation for language-task disentanglement
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:43](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3223s)

- **End:** [00:54:00](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3240s)

- **Question:** What is the motivation behind the hope that deep neural networks can disentangle language representation from task representation?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:54:01](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3241s)

- **End:** [00:56:04](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3364s)

- **Addresses:** Research motivation

- **Answer:** If task information can be isolated from language information, modular components can be swapped. This would allow leveraging massive amounts of unlabeled text data in low-resource languages to democratize access to models, even when labeled task data is scarce.



**Answer status:** Fully answered



8. Combinatorial efficiency in AdapterFusion
**Question**




- **Speaker:** Moderator

- **Start:** [00:56:39](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3399s)

- **End:** [00:57:13](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3433s)

- **Question:** Can the idea of AdapterFusion be used to take combinatorial advantage of adapters to have fewer adapters than total tasks?



**Answer**


**Response segment 1**




- **Speaker:** Jonas Pfeiffer

- **Start:** [00:57:15](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3435s)

- **End:** [00:59:30](https://www.youtube.com/watch?v=Hp5wBKeEDyY&t=3570s)

- **Addresses:** Scalability and multi-task learning

- **Answer:** Training requires looping through all adapters, which is inefficient. However, pruning is possible; one can train on a sample and then prune all but the most activated adapters for inference. This aligns with mixture-of-experts concepts, which the speakers suggest should be further investigated.



**Answer status:** Fully answered