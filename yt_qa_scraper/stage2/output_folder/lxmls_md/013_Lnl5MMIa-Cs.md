Questions and Answers During the Video
1. Defining Input Graph Production
**Question**




- **Speaker:** Audience Member (Yuan Zhang)

- **Start:** [00:32:34](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=1954s)

- **End:** [00:32:44](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=1964s)

- **Question:** Are the input graphs for each sentence in a corpus defined or produced?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:32:51](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=1971s)

- **End:** [00:33:28](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2008s)

- **Addresses:** Defining how input graphs are generated.

- **Answer:** They are often produced using existing structured prediction tools like parsers or correference systems. Additionally, they can be defined heuristically, such as linking mentions of entities within or across documents, which serves as an inductive bias.



**Answer status:** Fully answered.



2. Utility of Anonymity in GNNs
**Question**




- **Speaker:** Audience Member (Katya Savareva)

- **Start:** [00:33:30](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2010s)

- **End:** [00:33:38](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2018s)

- **Question:** Can anonymity in some way be useful for GNNs?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:33:41](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2021s)

- **End:** [00:35:18](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2118s)

- **Addresses:** Whether anonymity has utility in graph neural networks.

- **Answer:** While anonymity implies learning a model for a specific node, which can be challenging for unseen nodes in new graphs, there is a trade-off. Using unique identifiers and learning unique features for nodes is important for model expressivity. The practical implications of anonymity are still being investigated, but generally, unique features are preferred.



**Answer status:** Fully answered.



3. Weight Sharing in Input Graphs
**Question**




- **Speaker:** Audience Member (Ivan de Prado)

- **Start:** [00:35:19](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2119s)

- **End:** [00:35:26](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2126s)

- **Question:** The graph edges are different for each input, but the weights are shared, right?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:35:28](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2128s)

- **End:** [00:36:02](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2162s)

- **Addresses:** Confirming that GNN weights are shared across different graph inputs.

- **Answer:** Yes, weights are generally shared. The sharing architecture depends on the specific model, similar to how parameters can be shared or unique across layers in a transformer model.



**Answer status:** Fully answered.



4. Parameter Control in CGN Models
**Question**




- **Speaker:** Audience Member (Marco Guido)

- **Start:** [00:36:04](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2164s)

- **End:** [00:36:18](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2178s)

- **Question:** If the CGN is put between the encoder and decoder, does the benchmark consider base models with the same number of parameters?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:36:19](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2179s)

- **End:** [00:36:37](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2197s)

- **Addresses:** Verifying if performance improvements are due to model size or architecture.

- **Answer:** Yes, in the paper, they controlled for the number of parameters, for example, by inserting feed-forward layers to ensure the improvements were not solely because the model was larger.



**Answer status:** Fully answered.



5. Input Data Format: Adjacency Matrices
**Question**




- **Speaker:** Audience Member (Mohammad)

- **Start:** [00:36:38](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2198s)

- **End:** [00:36:46](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2206s)

- **Question:** Is the input data in the form of an adjacency matrix?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:36:47](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2207s)

- **End:** [00:37:12](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2232s)

- **Addresses:** Clarifying input data structures for GNNs.

- **Answer:** It depends on the tools used and whether the graph is sparse. Adjacency matrices are used in many cases, but for other models, alternative representations are computationally more effective.



**Answer status:** Fully answered.



6. Node Identification and Encoding
**Question**




- **Speaker:** Audience Member (Ivan de Prado)

- **Start:** [00:37:13](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2233s)

- **End:** [00:37:23](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2243s)

- **Question:** How are nodes identified? Is some kind of encoding included in the feature vector?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:37:24](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2244s)

- **End:** [00:37:50](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2270s)

- **Addresses:** Explaining how node identifiers are handled.

- **Answer:** They haven't explicitly used node identifiers, but because there is an encoder like an LSTM or transformer below, and transformers (like BERT) have position IDs, that information gets propagated into the graph neural network.



**Answer status:** Fully answered.



7. Weight Sharing in Syntactic Graphs
**Question**




- **Speaker:** Audience Member (Unknown speaker)

- **Start:** [00:39:39](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2379s)

- **End:** [00:39:50](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2390s)

- **Question:** Each sentence has different syntactic structures; therefore, in the generated syntactic graphs for the GNNs, do they need different weights, or how are they shared?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:39:51](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2391s)

- **End:** [00:40:23](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2423s)

- **Addresses:** Explaining how weights are shared across varying syntactic structures.

- **Answer:** Every sentence has a different syntactic structure predicted by a parser, but the parameters associated with edge types (syntactic dependency relations) are shared across all sentences.



**Answer status:** Fully answered.



8. Specific Improvements in Translation
**Question**




- **Speaker:** Audience Member (Marco Gaidu)

- **Start:** [00:41:25](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2485s)

- **End:** [00:41:36](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2496s)

- **Question:** Did you check what was improved in the translations—apart from BLEU scores—were there specific patterns improved over the baseline?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:41:37](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2497s)

- **End:** [00:43:10](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2590s)

- **Addresses:** Qualitative improvements in translation models.

- **Answer:** They did some informal checks. They noticed improvements in handling certain linguistic alternations (e.g., dative shifts) when integrating semantic structure, though there is no formal benchmark for these specific qualitative improvements.



**Answer status:** Partially answered (noted that there is no formal benchmark).



9. Latent Graph Discovery
**Question**




- **Speaker:** Audience Member (Juan Mancha)

- **Start:** [00:43:11](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2591s)

- **End:** [00:43:24](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2604s)

- **Question:** Do we need to know the graph structure in advance, or can we let the network discover it? Would that be related to attention?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [00:43:25](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2605s)

- **End:** [00:43:30](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2610s)

- **Addresses:** The possibility of latent graph discovery.

- **Answer:** This is a cool question that will be answered in the upcoming section of the talk.



**Answer status:** Reaction only (question redirected).



10. Utilizing Free Linguistic Information
**Question**




- **Speaker:** Audience Member (Philippe Diedrich)

- **Start:** [00:43:49](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2629s)

- **End:** [00:44:07](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=2647s)

- **Question:** Certain linguistic categories may be known with certainty—is it possible to utilize information like this that comes for free?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [01:20:08](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4808s)

- **End:** [01:21:35](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4895s)

- **Addresses:** Using heuristic/dictionary-based linguistic info.

- **Answer:** Yes, it is possible. It’s a question of what is complementary to what the encoders learn themselves. Using heuristics, such as linking identical mentions in text, is easy to specify and can be extremely useful because it provides an inductive bias that is hard to learn in an embedding space but easy to define in string space.



**Answer status:** Fully answered.



11. Hyperbolic Embeddings
**Question**




- **Speaker:** Audience Member (Daria)

- **Start:** [01:21:46](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4906s)

- **End:** [01:22:00](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4920s)

- **Question:** Could you comment on hyperbolic embeddings? They are harder to train and the improvement isn't much.



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [01:22:01](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4921s)

- **End:** [01:22:26](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4946s)

- **Addresses:** Providing an opinion on hyperbolic embeddings.

- **Answer:** He hasn't used them in his work and doesn't feel he should comment on them definitively, but he has heard mixed reports regarding their efficacy and training difficulty.



**Answer status:** Partially answered (Presenter avoids definitive opinion).



12. Induction vs. Linguistic Theory
**Question**




- **Speaker:** Panel Moderator

- **Start:** [01:22:37](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=4957s)

- **End:** [01:23:20](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=5000s)

- **Question:** When inducing structures, how often do you observe that the structure agrees with linguistic structure? Does it matter which downstream task you are optimizing for, or should you consider multiple tasks?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Ivan Titov)

- **Start:** [01:23:21](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=5001s)

- **End:** [01:25:27](https://www.youtube.com/watch?v=Lnl5MMIa-Cs&t=5127s)

- **Addresses:** Agreement between induced structure and linguistic theory.

- **Answer:** It depends heavily on the downstream task. Induced structures often differ from formal linguistic theory because they adapt to be useful for the task at hand. While sharing across tasks can help, inducing structures that look like linguistic theory usually requires an extra effort or specific inductive biases within the architecture.



**Answer status:** Fully answered.