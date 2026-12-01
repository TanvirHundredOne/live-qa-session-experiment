Questions and Answers During the Video
1. Goal of doubling language coverage
**Question**




- **Speaker:** Angela Fan

- **Start:** [00:02:11](https://www.youtube.com/watch?v=ckNMsUuLryM&t=131s)

- **End:** [00:02:37](https://www.youtube.com/watch?v=ckNMsUuLryM&t=157s)

- **Question:** What would it take to actually be able to double the coverage of translation models from the 100 or so languages supported today?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:02:39](https://www.youtube.com/watch?v=ckNMsUuLryM&t=159s)

- **End:** [00:03:00](https://www.youtube.com/watch?v=ckNMsUuLryM&t=180s)

- **Addresses:** 1

- **Answer:** Achieving this requires more than just listing supported languages; it necessitates creating high-quality, safe, and usable translation models. The speaker notes that this is supported by the context of existing progress in machine translation, from high-resource language data like European Parliament transcripts to recent developments in low-resource language initiatives.



**Answer status:** Fully answered



2. Research Problem Validation
**Question**




- **Speaker:** Angela Fan

- **Start:** [00:05:07](https://www.youtube.com/watch?v=ckNMsUuLryM&t=307s)

- **End:** [00:05:15](https://www.youtube.com/watch?v=ckNMsUuLryM&t=315s)

- **Question:** How do we know we're working on a real problem, especially when it is really close to people?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:05:15](https://www.youtube.com/watch?v=ckNMsUuLryM&t=315s)

- **End:** [00:06:58](https://www.youtube.com/watch?v=ckNMsUuLryM&t=418s)

- **Addresses:** 2

- **Answer:** The speaker explains that they adopted a social science approach, conducting interviews with 44 native speakers across 36 different languages. This helped them understand the technological needs of these speakers and confirmed the fear that many low-resource languages are in decline due to shifts in education and the current lack of high-quality, reliable machine translation for their languages.



**Answer status:** Fully answered



3. Need for Seed Data
**Question**




- **Speaker:** Angela Fan

- **Start:** [00:13:06](https://www.youtube.com/watch?v=ckNMsUuLryM&t=786s)

- **End:** [00:13:25](https://www.youtube.com/watch?v=ckNMsUuLryM&t=805s)

- **Question:** Why create a seed data set like NLB Seed for languages that really don't have anything?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:13:25](https://www.youtube.com/watch?v=ckNMsUuLryM&t=805s)

- **End:** [00:13:58](https://www.youtube.com/watch?v=ckNMsUuLryM&t=838s)

- **Addresses:** 3

- **Answer:** Because you cannot start from nothing; you need a bootstrap source. The speaker notes that while many have used religious texts like the Bible, those are limited in domain, so they created NLB Seed to provide a high-quality, general-domain foundation for tasks like training language identification models or sentence encoders.



**Answer status:** Fully answered



4. Multilingual Distillation
**Question**




- **Speaker:** Angela Fan

- **Start:** [00:17:12](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1032s)

- **End:** [00:17:26](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1046s)

- **Question:** Why do you need to do multilingual distillation; why can't you just train a bunch of different student models per language family?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:17:26](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1046s)

- **End:** [00:18:03](https://www.youtube.com/watch?v=ckNMsUuLryM&t=1083s)

- **Addresses:** 4

- **Answer:** Distillation is necessary because for mining, the embeddings must exist in the same shared space. Training separate models independently offers no constraint for them to align, whereas using a teacher model with a cosine loss to minimize distance ensures a constrained space where any language can be mined against another.



**Answer status:** Fully answered



5. Profanity and Native Speaker Consultation
**Question**




- **Speaker:** Audience Member

- **Start:** [00:41:57](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2517s)

- **End:** [00:42:12](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2532s)

- **Question:** Did you consult with a lot of native speakers for things like profanity, and how were you able to get access to low-resource languages to ensure translations are correct?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:42:14](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2534s)

- **End:** [00:42:53](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2573s)

- **Addresses:** 5

- **Answer:** The speaker confirms it is critical to consult native speakers throughout the development process. They interviewed speakers initially, hired a professional translation team specifically for this project, and now keep toxicity lists open to community contributions via GitHub.



**Answer status:** Fully answered



6. Time spent on Data Pipeline
**Question**




- **Speaker:** Audience Member

- **Start:** [00:43:03](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2583s)

- **End:** [00:43:10](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2590s)

- **Question:** Do you spend most of your time in the data pipeline stage?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:43:13](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2593s)

- **End:** [00:43:48](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2628s)

- **Addresses:** 6

- **Answer:** The effort was approximately a 50/50 split between data pipeline work and the modeling/evaluation phase. Data work is fundamental because high-quality data is a prerequisite for a quality model, but extensive iteration is also needed on the modeling side once the data is set.



**Answer status:** Fully answered



7. Data Mining Methods
**Question**




- **Speaker:** Audience Member

- **Start:** [00:43:48](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2628s)

- **End:** [00:43:56](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2636s)

- **Question:** For data mining, do you use something like Selenium, or how do you mine the web?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:43:56](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2636s)

- **End:** [00:44:45](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2685s)

- **Addresses:** 7

- **Answer:** They start by downloading dumps of common crawl, then use HTML parsers and large-scale processing pipelines (e.g., Spark). This involves splitting sentences, running language identification, and applying heuristic cleaning, which can be challenging for languages that lack clear sentence boundaries like Thai.



**Answer status:** Fully answered



8. Role of Common Crawl
**Question**




- **Speaker:** Audience Member

- **Start:** [00:44:48](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2688s)

- **End:** [00:44:56](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2696s)

- **Question:** What is common crawl, is it software that you use for data?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:44:56](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2696s)

- **End:** [00:45:03](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2703s)

- **Addresses:** 8

- **Answer:** It is essentially an open-source, periodically updated version of the web that is available for download at commoncrawl.org.



**Answer status:** Fully answered



9. Performance of ChatGPT/GPT-4
**Question**




- **Speaker:** Audience Member

- **Start:** [00:45:14](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2714s)

- **End:** [00:45:26](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2726s)

- **Question:** How does ChatGPT and GPT-4 do on this, and does just more scale and pre-training data help for low-resource machine translation?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:45:27](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2727s)

- **End:** [00:46:17](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2777s)

- **Addresses:** 9

- **Answer:** While scaling helps high-resource languages due to innate generalization, performance remains difficult for low-resource languages on translation benchmarks. Language models trained for a general objective often score worse on translation tasks compared to dedicated translation models, which are specifically optimized to align meaning between languages.



**Answer status:** Fully answered



10. Fine-tuning vs. Contextual Examples
**Question**




- **Speaker:** Audience Member

- **Start:** [00:46:36](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2796s)

- **End:** [00:46:39](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2799s)

- **Question:** So just to clarify, you said language models trained with a translation objective do better?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:46:45](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2805s)

- **End:** [00:46:58](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2818s)

- **Addresses:** 10

- **Answer:** Yes, fine-tuning for a specific translation task generally yields better performance on benchmarks compared to few-shot or in-context learning methods.



**Answer status:** Fully answered



11. Domain Adaptation and Retrieval
**Question**




- **Speaker:** Audience Member

- **Start:** [00:47:00](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2820s)

- **End:** [00:47:17](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2837s)

- **Question:** Do you see this being similar to fine-tuning on particular expert domains which might have less data and low resources, as well as domain-specific jargon?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:47:18](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2838s)

- **End:** [00:47:47](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2867s)

- **Addresses:** 11

- **Answer:** Yes, if they were restarting the project, they would explore domain adaptation and retrieval-based approaches. These are promising for translation and language modeling, allowing the model to adapt to separate domains where relevant text can be retrieved.



**Answer status:** Fully answered



12. Zero-shot vs. Base Model results
**Question**




- **Speaker:** Audience Member

- **Start:** [00:48:00](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2880s)

- **End:** [00:48:15](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2895s)

- **Question:** On one of the slides I think you showed some peak results with zero-shot that were higher than the base model; do you think that's because there might still be some overfitting on those low-resource languages?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:48:17](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2897s)

- **End:** [00:49:15](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2955s)

- **Addresses:** 12

- **Answer:** The speaker explains that they did not mine all 200x200 possible cross-pairs because of the combinatorial explosion. The observed "zero-shot" results occur in directions where they don't have direct training data but where the model has seen both the input and output languages. The good results indicate generalization, though overall performance is lower than supervised directions because not every pair is covered.



**Answer status:** Fully answered



13. Transcription and Audio Information
**Question**




- **Speaker:** Audience Member

- **Start:** [00:49:25](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2965s)

- **End:** [00:49:33](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2973s)

- **Question:** Do you also do something related to transcription or audio information?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:49:34](https://www.youtube.com/watch?v=ckNMsUuLryM&t=2974s)

- **End:** [00:50:06](https://www.youtube.com/watch?v=ckNMsUuLryM&t=3006s)

- **Addresses:** 13

- **Answer:** While not in the NLLB project, they released a follow-up work called SeamlessM4T which is a joint model for both speech and text translation, which does leverage audio transcription to bridge spoken and written data.



**Answer status:** Fully answered



14. Supervised Fine-tuning Efficacy
**Question**




- **Speaker:** Audience Member

- **Start:** [00:50:07](https://www.youtube.com/watch?v=ckNMsUuLryM&t=3007s)

- **End:** [00:50:09](https://www.youtube.com/watch?v=ckNMsUuLryM&t=3009s)

- **Question:** Wait just to clarify, the supervised fine-tuning it worked better right compared to other methods?



**Answer**


**Response segment 1**




- **Speaker:** Angela Fan

- **Start:** [00:50:16](https://www.youtube.com/watch?v=ckNMsUuLryM&t=3016s)

- **End:** [00:51:19](https://www.youtube.com/watch?v=ckNMsUuLryM&t=3079s)

- **Addresses:** 14

- **Answer:** Supervised fine-tuning wasn't as common a few years ago when this work started, but in the current literature, it remains the best approach for using large language models for translation. However, as base foundation models improve, the need for domain-specific fine-tuning is likely to decrease.



**Answer status:** Fully answered