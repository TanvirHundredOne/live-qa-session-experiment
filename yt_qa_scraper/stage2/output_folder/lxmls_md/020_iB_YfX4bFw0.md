Questions and Answers During the Video
1. System Paper Motivation
**Question**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:00:43](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=43s)

- **End:** [00:00:51](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=51s)

- **Question:** What is so interesting about the system paper at a shared task in machine translation?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:01:03](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=63s)

- **End:** [00:02:37](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=157s)

- **Addresses:** The value of system papers and shared tasks.

- **Answer:** It is an interesting and high-quality piece of work that provides an overview of work done in Edinburgh on NMT. It serves as a good example of how to conduct research with strong baselines, ablation studies, and correct results. Additionally, shared tasks allow the community to form a consensus on what works and what does not by reproducing research across a broad range of language pairs.



**Answer status:** Fully answered



2. Pre-processing steps
**Question**




- **Speaker:** Audience member

- **Start:** [00:47:19](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2839s)

- **End:** [00:47:35](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2855s)

- **Question:** Did you do more than just tokenization like Moses for example?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:47:38](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2858s)

- **End:** [00:47:54](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2874s)

- **Addresses:** Pre-processing requirements.

- **Answer:** It is very basic pre-processing: normalize for UTF-8, remove very long and very short sentences, tokenize, and truecase.



**Answer status:** Fully answered



3. Domain adaptation methodology
**Question**




- **Speaker:** Audience member

- **Start:** [00:48:08](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2888s)

- **End:** [00:48:19](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2899s)

- **Question:** How did you do domain adaptation? Did you just add bilingual text in the domain?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:48:26](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2906s)

- **End:** [00:49:37](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2977s)

- **Addresses:** Method for domain adaptation.

- **Answer:** NMT models are data-greedy and require large amounts of data. If you have in-domain monolingual data, back-translating that and adding it to the parallel training data (at a ratio of about one-to-one) works well.



**Answer status:** Fully answered



4. Loss function in end-to-end NMT
**Question**




- **Speaker:** Audience member

- **Start:** [00:49:42](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=2982s)

- **End:** [00:50:29](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3029s)

- **Question:** When you are training the neural net, what loss function is used, and has anyone tried to bake something like the BLEU score into the loss?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:50:26](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3026s)

- **End:** [00:51:24](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3084s)

- **Addresses:** Loss function and alternative metrics.

- **Answer:** The loss function is entropy. Regarding using BLEU (or the inverse), there was a paper on "minimum risk training" where you do standard training to convergence, then produce n-best lists and score them using BLEU. However, the team reproduced it and it did not work.



**Answer status:** Fully answered



5. Feasibility of NMT research with limited resources
**Question**




- **Speaker:** Audience member

- **Start:** [00:51:43](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3103s)

- **End:** [00:52:08](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3128s)

- **Question:** What do you need to do in order to make your improvement of a new machine translation feature believable if you are not Google and not the University of Edinburgh with limited resources?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:52:22](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3142s)

- **End:** [00:53:13](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3193s)

- **Addresses:** Best practices for resource-constrained research.

- **Answer:** You must do your absolute best given your constraints. You must absolutely test on at least two language pairs, as results on one are questionable. Practices like checkpoint ensembling do not cost extra. The research must be as convincing as possible.



**Answer status:** Fully answered



6. Training NMT on CPU clusters
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:34](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3214s)

- **End:** [00:54:27](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3267s)

- **Question:** Whether it is possible to use a cluster of CPUs instead of GPUs to train large-scale deep neural networks?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:54:30](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3270s)

- **End:** [00:55:23](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3323s)

- **Addresses:** Feasibility of CPU training.

- **Answer:** The team puts effort into CPUs for decoding (production), but training on CPUs is incredibly slow. The speaker advises that everyone should just try to use GPUs for training.



**Answer status:** Fully answered



7. Layer Normalization performance and NCE
**Question**




- **Speaker:** Audience member

- **Start:** [00:55:34](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3334s)

- **End:** [00:56:34](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3394s)

- **Question:** Did you find that layer normalization runs slower on LSTMs, and have you considered using Noise Contrastive Estimation (NCE)?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:55:57](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3357s)

- **End:** [00:57:01](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3421s)

- **Addresses:** Layer norm speed and NCE usage.

- **Answer:** Regarding layer norm: it might run slower, but the model converged much, much faster. Regarding NCE: the team has looked at it, but the speaker cannot remember the exact outcome. She encourages others to publish their results if they find it effective.



**Answer status:** Fully answered



8. Parameter tying
**Question**




- **Speaker:** Audience member

- **Start:** [00:57:18](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3438s)

- **End:** [00:57:28](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3448s)

- **Question:** Regarding the tied embeddings feature, did these models use that?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:57:28](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3448s)

- **End:** [00:57:48](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3468s)

- **Addresses:** Use of tied embeddings.

- **Answer:** Yes, to train a deep model on a single GPU, the team needed to make the model smaller, so parameter tying was one of the first things they tried.



**Answer status:** Fully answered



9. Integrating morphological/linguistic info
**Question**




- **Speaker:** Audience member

- **Start:** [00:58:08](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3488s)

- **End:** [00:58:27](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3507s)

- **Question:** Do you think it is possible to add morphological information and part-of-speech tagging to improve NMT, similar to phrase-based models?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [00:58:29](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3509s)

- **End:** [00:59:33](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3573s)

- **Addresses:** Use of external linguistic features in NMT.

- **Answer:** Yes, it helps. Her collaborators had a paper at ACL where they used POS tags and dependency labels, concatenating their embeddings with word embeddings on the source side. While somewhat "heretical" in pure end-to-end research, it helped across several language pairs.



**Answer status:** Fully answered



10. Ensemble methodology
**Question**




- **Speaker:** Audience member

- **Start:** [01:00:32](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3632s)

- **End:** [01:00:58](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3658s)

- **Question:** Did you train four different architectures for the ensemble, or train the same model four times with different random seeds?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [01:00:58](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3658s)

- **End:** [01:01:23](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3683s)

- **Addresses:** Ensemble configuration.

- **Answer:** You have to start with different seeds and shuffle data differently. If you have the same seed and the same shuffle, you will not get much out of your independent ensembles.



**Answer status:** Fully answered



11. Training time comparison
**Question**




- **Speaker:** Audience member

- **Start:** [01:01:23](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3683s)

- **End:** [01:01:37](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3697s)

- **Question:** I am curious how the training time for this year's submission compared to last year.



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [01:01:42](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3702s)

- **End:** [01:02:08](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3728s)

- **Addresses:** Comparison of training time.

- **Answer:** They did not record the exact time to convergence. Layer normalization made it converge faster, but the deeper models made it converge slower, so overall it seems similar to last year, between a week and two and a half weeks.



**Answer status:** Fully answered



12. Word ambiguity and WSD
**Question**




- **Speaker:** Audience member

- **Start:** [01:02:22](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3742s)

- **End:** [01:02:46](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3766s)

- **Question:** What about word ambiguity? What do you think of NMT and word sense disambiguation?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [01:02:49](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3769s)

- **End:** [01:03:45](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3825s)

- **Addresses:** Word sense disambiguation in NMT.

- **Answer:** Ambiguity is one of the great challenges. You could use extra linguistic information like word sense disambiguation labels as added input to help. This is something they should try.



**Answer status:** Fully answered



13. Choice of deeper model architecture
**Question**




- **Speaker:** Audience member

- **Start:** [01:03:58](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3838s)

- **End:** [01:04:22](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3862s)

- **Question:** Regarding the deeper models, do you make a difference between some language pairs for using deep transition networks vs stacked RNNs?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [01:04:23](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3863s)

- **End:** [01:05:17](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3917s)

- **Addresses:** Model selection strategy.

- **Answer:** It would have been good to use one architecture for all, but different researchers were interested in different things. The paper describes which model was used for which language pair. Four layers were used for each.



**Answer status:** Fully answered



14. Fluency vs Adequacy improvements
**Question**




- **Speaker:** Audience member

- **Start:** [01:05:25](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3925s)

- **End:** [01:05:41](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3941s)

- **Question:** Compared with the system from last year, did you notice that the translations were mostly more fluent or did you observe improvements in adequacy?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [01:05:42](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3942s)

- **End:** [01:06:07](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3967s)

- **Addresses:** Quality improvements (fluency vs adequacy).

- **Answer:** There were still some critical errors, but they were not very frequent (one in a few hundred or thousand). This was similar to last year.



**Answer status:** Partially answered (Does not explicitly distinguish if fluency or adequacy improved most, only notes error frequency.)



15. Bottlenecks and multi-task learning
**Question**




- **Speaker:** Audience member

- **Start:** [01:06:08](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=3968s)

- **End:** [01:06:41](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=4001s)

- **Question:** Do you have an intuition of what is the actual bottleneck, and would training a system in a multi-task scenario help (like producing the translation and replicating the input)?



**Answer**


**Response segment 1**




- **Speaker:** Alexandra Birch (Presenter)

- **Start:** [01:06:42](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=4002s)

- **End:** [01:07:44](https://www.youtube.com/watch?v=iB_YfX4bFw0&t=4064s)

- **Addresses:** Bottlenecks and reconstruction/multi-tasking.

- **Answer:** They have been experimenting with reconstruction (producing the source), but have not seen real BLEU score improvements. This needs human evaluation to check if adequacy improves even if BLEU (fluency) does not.



**Answer status:** Fully answered