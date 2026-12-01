Questions and Answers During the Video
1. Why use sparse MoE instead of dense models?
**Question**




- **Speaker:** Audience member

- **Start:** [00:30:19](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1819s)

- **End:** [00:31:32](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1892s)

- **Question:** The audience member asks why Mixtral chose sparse Mixture of Experts (SMoE) when others are moving toward dense models for domain-specific tasks in confined scopes, noting it feels like the opposite of the current trend.



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:31:36](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1896s)

- **End:** [00:32:06](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1926s)

- **Addresses:** Why use SMoE instead of dense models?

- **Answer:** Albert explains that for edge devices, dense models are often better due to memory constraints because sparse MoE models require loading all experts into memory, which is challenging for devices with limited RAM.



**Response segment 2**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:32:06](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1926s)

- **End:** [00:32:44](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=1964s)

- **Addresses:** Benefits of SMoE

- **Answer:** For cloud serving, MoE models offer an advantage in performance-to-cost ratio because each token only uses a fraction of the total parameters.



**Answer status:** Fully answered



2. Fine-tuning models on images
**Question**




- **Speaker:** Audience member

- **Start:** [00:33:36](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2016s)

- **End:** [00:35:56](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2156s)

- **Question:** The audience member notes issues with fine-tuning models like Gemini, ChatGPT, and Llama on image data, especially when transferring 5,000–10,000 images into a textual format, and asks about overcoming this in open-source models.



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:36:00](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2160s)

- **End:** [00:36:23](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2183s)

- **Addresses:** Fine-tuning on images

- **Answer:** Albert admits uncertainty about the root cause but suggests that open-source (or open-weights) models offer an advantage because users have more control over the weights and can see what they are doing.



**Answer status:** Partially answered



3. Source of MoE performance improvements
**Question**




- **Speaker:** Audience member

- **Start:** [00:36:37](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2197s)

- **End:** [00:37:07](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2227s)

- **Question:** The audience member asks whether MoE improvements come from parallelization/compute efficiency (putting experts on different GPUs) or from the sparsity itself.



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:37:09](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2229s)

- **End:** [00:38:39](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2319s)

- **Addresses:** Source of MoE performance gains

- **Answer:** Albert explains there are two dimensions: 1) Performance, where MoE's wide MLP layers allow storing more knowledge; and 2) Inference efficiency, where selecting only 13B parameters per token makes inference more efficient.



**Answer status:** Fully answered



4. Thoughts on Mixture of Depths
**Question**




- **Speaker:** Audience member

- **Start:** [00:38:41](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2321s)

- **End:** [00:38:53](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2333s)

- **Question:** The audience member asks for thoughts on the 'Mixture of Depths' paper as a form of sparsity.



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:38:54](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2334s)

- **End:** [00:39:56](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2396s)

- **Addresses:** Mixture of Depths paper

- **Answer:** Albert states that sparsity helps with adaptive computation. He distinguishes between the Mixture of Depths approach (selecting different amounts of computation for tokens) and their MoE approach (selecting different experts), noting both aim to engage only relevant parameters.



**Answer status:** Fully answered



5. Scaling routing and communication cost
**Question**




- **Speaker:** Audience member

- **Start:** [00:40:19](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2419s)

- **End:** [00:40:36](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2436s)

- **Question:** The audience member asks how routing and communication costs scale relative to the number of experts and parameters.



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:40:37](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2437s)

- **End:** [00:41:37](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2497s)

- **Addresses:** Scaling of communication costs

- **Answer:** Albert explains that communication costs depend on the number of experts and their size. Moving tokens between GPUs or nodes is expensive; if experts do not fit on one node, communication costs grow significantly and are proportional to token routing.



**Answer status:** Fully answered



6. Why is Llama 3 not using MoE?
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:42:07](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2527s)

- **End:** [00:42:24](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2544s)

- **Question:** Stephen asks if Albert has comments on why Llama 3 might not be using MoE.



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:42:24](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2544s)

- **End:** [00:42:24](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2544s)

- **Addresses:** Llama 3 architecture

- **Answer:** No answer found (Albert says he doesn't know).



**Answer status:** No answer found



7. Future of MoE in foundation models
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:42:29](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2549s)

- **End:** [00:42:43](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2563s)

- **Question:** Will MoE be incorporated into other large foundation models, or remain a subset for certain cases?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:42:44](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2564s)

- **End:** [00:43:27](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2607s)

- **Addresses:** Future of MoE

- **Answer:** Albert confirms MoE will be incorporated into other models, noting that dense models are better for edge devices, but MoE shines at scale (high throughput).



**Answer status:** Fully answered



8. Can MoE outperform domain-specific models?
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:43:33](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2613s)

- **End:** [00:43:40](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2620s)

- **Question:** Can MoE models outperform domain-specific models at their respective tasks?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:43:43](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2623s)

- **End:** [00:44:48](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2688s)

- **Addresses:** MoE vs domain-specific models

- **Answer:** Albert says models specifically trained for a domain through continued pre-training are very hard to beat. He notes that their MoE experts do not traditionally specialize in domains like medicine or coding, but rather store non-interpretable concepts.



**Answer status:** Fully answered



9. MoE layers at early vs deep layers
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:44:49](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2689s)

- **End:** [00:45:05](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2705s)

- **Question:** Has there been study on whether MoE layers should be at both early and deep layers, as opposed to only late fusion?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:45:06](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2706s)

- **End:** [00:46:32](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2792s)

- **Addresses:** Positioning of MoE layers

- **Answer:** Albert discusses the standard practice of repeating identical layers for safety/simplicity. He mentions papers trying random layer orders but suggests a consistent architecture is the safest choice for high performance.



**Answer status:** Fully answered



10. How are the eight experts built?
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:46:37](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2797s)

- **End:** [00:46:46](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2806s)

- **Question:** Are the eight experts fine-tuned on different data sets?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:46:48](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2808s)

- **End:** [00:46:58](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2818s)

- **Addresses:** How experts are built

- **Answer:** Albert says they are trained on roughly the same data sets.



**Answer status:** Fully answered



11. Learning to route vs random mapping
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:47:01](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2821s)

- **End:** [00:47:12](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2832s)

- **Question:** Some work suggests learning to route doesn't perform better than random mapping; do you have thoughts on this?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:47:13](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2833s)

- **End:** [00:48:05](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2885s)

- **Addresses:** Routing vs random mapping

- **Answer:** Albert says he would be surprised if that were true, though not extremely so. He maintains that learned gating should provide an advantage over random selection.



**Answer status:** Fully answered



12. Development process and failed experiments
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:48:07](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2887s)

- **End:** [00:48:21](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2901s)

- **Question:** Could you speak about the development process, including design choices and hyperparameters that did not work?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:48:22](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2902s)

- **End:** [00:49:57](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=2997s)

- **Addresses:** Development and design process

- **Answer:** Albert emphasizes starting with inference needs in mind (e.g., fitting in 80GB VRAM) and conducting scaling law searches to ensure the best performance-cost ratio.



**Answer status:** Fully answered



13. Inference runtime GPU memory footprint
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:50:00](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3000s)

- **End:** [00:50:18](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3018s)

- **Question:** What is the inference runtime GPU memory footprint for 7B vs 8x7B?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:50:19](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3019s)

- **End:** [00:51:49](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3109s)

- **Addresses:** Memory footprint differences

- **Answer:** Albert explains that if you load all experts into memory, the ratio matches the total parameters (46.7B to 7B). He mentions that one could keep some experts on CPU, though that incurs latency penalties.



**Answer status:** Fully answered



14. Rule of thumb for equivalent dense parameters
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:51:51](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3111s)

- **End:** [00:52:20](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3140s)

- **Question:** Do you have a rule of thumb for estimating the equivalent dense parameter count (e.g., geometric mean)?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:52:21](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3141s)

- **End:** [00:52:45](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3165s)

- **Addresses:** Rule of thumb for dense equivalence

- **Answer:** Albert believes the suggested rule of thumb is reasonable, though it depends on the quality of training data and the number of tokens.



**Answer status:** Fully answered



15. Reverse experiment on the "treasure hunted" expert
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:52:47](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3167s)

- **End:** [00:53:01](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3181s)

- **Question:** Was there a reverse experiment of removing all experts except the crucial number three?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:53:01](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3181s)

- **End:** [00:53:23](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3203s)

- **Addresses:** Reverse experiment request

- **Answer:** Albert says it is a great question and encourages the user to try it (it would be trimming it back to a 7B model).



**Answer status:** No answer found (encouraged as an experiment)



16. Why is 8x7B better at reasoning?
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:53:25](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3205s)

- **End:** [00:53:36](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3216s)

- **Question:** Why is 8x7B significantly better at reasoning compared to the 7B; are they learning better internal algorithms?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:53:37](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3217s)

- **End:** [00:54:45](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3285s)

- **Addresses:** Reasoning capabilities

- **Answer:** Albert says this is highly speculative, noting that benchmarks are ambiguous about what constitutes "knowledge" versus "reasoning."



**Answer status:** Uncertain



17. Challenges in serving if memory-bound
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:54:46](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3286s)

- **End:** [00:54:59](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3299s)

- **Question:** If we are constantly bounded by GPU memory instead of compute, does MoE make it harder to serve (besides communication overhead)?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:55:01](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3301s)

- **End:** [00:56:14](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3374s)

- **Addresses:** Memory-bound serving

- **Answer:** Yes, if memory-bounded, MoE presents more challenges because you have to load all experts. However, at high batch sizes, the throughput advantage makes it worth the trouble.



**Answer status:** Fully answered



18. Clarification on architecture
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:56:25](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3385s)

- **End:** [00:56:45](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3405s)

- **Question:** Does each layer include attention, routing, and experts, or is it attention then routing then experts?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:56:48](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3408s)

- **End:** [00:57:43](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3463s)

- **Addresses:** Architecture layout

- **Answer:** Albert clarifies it follows the Mistral 7B structure (normalization, attention residual, MLP residual), where the MLP block is replaced by the MoE block (routing + 8 experts).



**Answer status:** Fully answered



19. Load balancing losses
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:57:59](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3479s)

- **End:** [00:58:12](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3492s)

- **Question:** Did you run into difficulties training due to load balancing losses and discontinuities?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:58:13](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3493s)

- **End:** [00:58:56](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3536s)

- **Addresses:** Load balancing issues

- **Answer:** Yes, you need to balance loads, but they did not run into "big troubles" during training.



**Answer status:** Fully answered



20. MoE vs RAG approach
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:58:59](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3539s)

- **End:** [00:59:11](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3551s)

- **Question:** When would an MoE approach be preferred to a RAG approach in a given domain?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:59:12](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3552s)

- **End:** [00:59:35](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3575s)

- **Addresses:** MoE vs RAG

- **Answer:** Albert explains these are orthogonal; you can use both together.



**Answer status:** Fully answered



21. Swapping out experts for domain-specific ones
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [00:59:36](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3576s)

- **End:** [00:59:51](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3591s)

- **Question:** Can you swap out one expert and insert a domain-specific expert that wasn't trained on the same data set?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [00:59:52](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3592s)

- **End:** [01:00:53](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3653s)

- **Addresses:** Modular experts

- **Answer:** It is possible, but you would need to continue training the gating layers so they know how to route to the new expert.



**Answer status:** Fully answered



22. Training computation and gradients
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [01:00:55](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3655s)

- **End:** [01:01:13](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3673s)

- **Question:** Is MoE less computationally intensive during training since gradients are 7B, and how do gradients backprop through the routing head?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [01:01:14](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3674s)

- **End:** [01:02:08](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3728s)

- **Addresses:** Training efficiency and backprop

- **Answer:** All operations are end-to-end differentiable, and the training cost is proportional to the number of active parameters.



**Answer status:** Fully answered



23. Scaling beyond 8x7B (e.g., 128 experts)
**Question**




- **Speaker:** Stephen (Host)

- **Start:** [01:02:11](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3731s)

- **End:** [01:02:35](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3755s)

- **Question:** For even bigger models like 8x22 or 128 experts, do you see further serving challenges when one GPU cannot hold a full expert?



**Answer**


**Response segment 1**




- **Speaker:** Albert Jiang (Presenter)

- **Start:** [01:02:36](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3756s)

- **End:** [01:04:16](https://www.youtube.com/watch?v=RcJ1YXHLv5o&t=3856s)

- **Addresses:** Scaling to 128 experts

- **Answer:** Albert notes that 128 experts would be super exciting for specialization but very hard to serve, as it would likely require multi-node infrastructure, so it is something to leave to model providers.



**Answer status:** Fully answered