---
tags: ["reading-list", "ilya-sutskever", "llm", "genai", "deep-learning", "curriculum"]
---

# Ilya Sutskever's Top 30 Recommended Papers (LLM & GenAI Foundations)

> *"If you really learn all of these, you'll know 90% of what matters today."*  
> — Ilya Sutskever's foundational deep learning & AI reading list shared with John Carmack.

This tracker contains the **27 canonical entries** from Ilya Sutskever's widely circulated shared reading list, plus **3 foundational companion classics** (`#28–#30`: *Seq2Seq*, *GPT-3*, and *Chinchilla*) that bridge the list directly to modern LLM scaling and in-context learning.

---

## 🚦 Suggested Study Phases

1. **Phase 1 — Engineering & Classic Architectures:** Start with `CS231n`, `AlexNet`, `ResNet`, `Identity Mappings`, and Karpathy's + Olah's RNN/LSTM guides.
2. **Phase 2 — Sequence-to-Sequence, Attention & Transformers:** Read `Seq2Seq`, `Bahdanau Attention`, `Attention Is All You Need`, and code along with `The Annotated Transformer`.
3. **Phase 3 — Memory, Relational Reasoning & Graphs:** Study `Pointer Networks`, `Order Matters`, `NTM`, `MPNN`, `Relation Networks`, and `Relational RNNs`.
4. **Phase 4 — Scaling, Systems & Modern LLMs:** Dive into `Deep Speech 2`, `GPipe`, `Scaling Laws`, `GPT-3`, `Chinchilla`, and `VLAE`.
5. **Phase 5 — Information Theory & Deep Foundations:** Synthesize everything through `Complexodynamics`, `Coffee Automaton`, `Hinton MDL`, `Grünwald MDL`, `Kolmogorov Complexity`, and `Machine Super Intelligence`.

---

## ✅ Complete 30-Paper Checklist

### 1. Foundations & Information Theory
* [ ] **#2** — Scott Aaronson (2011) — *[The First Law of Complexodynamics](../topics/01-foundations-and-information-theory/01_First-Law-of-Complexodynamics-2011.md)* ([Blog](https://scottaaronson.blog/?p=762))
* [ ] **#6** — Geoffrey E. Hinton & Drew van Camp (1993) — *[Keeping Neural Networks Simple by Minimizing the Description Length of the Weights](../topics/01-foundations-and-information-theory/04_Keeping-Neural-Networks-Simple-MDL-1993.md)* ([PDF](https://www.cs.toronto.edu/~hinton/absps/colt93.pdf))
* [ ] **#20** — Scott Aaronson, Sean M. Carroll & Lauren Ouellette (2014) — *[Quantifying the Rise and Fall of Complexity in Closed Systems: The Coffee Automaton](../topics/01-foundations-and-information-theory/02_Coffee-Automaton-2014.md)* ([arXiv:1405.6903](https://arxiv.org/abs/1405.6903))
* [ ] **#24** — Peter D. Grünwald (2004) — *[A Tutorial Introduction to the Minimum Description Length Principle](../topics/01-foundations-and-information-theory/03_MDL-Tutorial-Grunwald-2004.md)* ([arXiv:math/0406077](https://arxiv.org/abs/math/0406077))
* [ ] **#25** — Shane Legg (2008) — *[Machine Super Intelligence](../topics/01-foundations-and-information-theory/06_Machine-Super-Intelligence-2008.md)* ([PDF](https://www.vetta.org/documents/Machine_Super_Intelligence.pdf))
* [ ] **#26** — A. Shen, V. A. Uspensky & N. Vereshchagin (2017) — *[Kolmogorov Complexity and Algorithmic Randomness (p. 434+)](../topics/01-foundations-and-information-theory/05_Kolmogorov-Complexity-and-Algorithmic-Randomness-2017.md)* ([PDF](https://www.lirmm.fr/~ashen/kolmbook-eng-scan.pdf))

### 2. Sequence Modeling & RNNs
* [ ] **#3** — Andrej Karpathy (2015) — *[The Unreasonable Effectiveness of Recurrent Neural Networks](../topics/02-sequence-modeling-and-rnns/01_Unreasonable-Effectiveness-of-RNNs-2015.md)* ([Blog](https://karpathy.github.io/2015/05/21/rnn-effectiveness/))
* [ ] **#4** — Christopher Olah (2015) — *[Understanding LSTM Networks](../topics/02-sequence-modeling-and-rnns/02_Understanding-LSTM-Networks-2015.md)* ([Blog](https://colah.github.io/posts/2015-08-Understanding-LSTMs/))
* [ ] **#5** — Wojciech Zaremba, Ilya Sutskever & Oriol Vinyals (2014) — *[Recurrent Neural Network Regularization](../topics/02-sequence-modeling-and-rnns/03_RNN-Regularization-2014.md)* ([arXiv:1409.2329](https://arxiv.org/abs/1409.2329))
* [ ] **#7** — Oriol Vinyals, Meire Fortunato & Navdeep Jaitly (2015) — *[Pointer Networks](../topics/02-sequence-modeling-and-rnns/05_Pointer-Networks-2015.md)* ([arXiv:1506.03134](https://arxiv.org/abs/1506.03134))
* [ ] **#9** — Oriol Vinyals, Samy Bengio & Manjunath Kudlur (2015) — *[Order Matters: Sequence to Sequence for Sets](../topics/02-sequence-modeling-and-rnns/06_Order-Matters-Seq2Seq-for-Sets-2015.md)* ([arXiv:1511.06391](https://arxiv.org/abs/1511.06391))
* [ ] **#28** *(Companion)* — Ilya Sutskever, Oriol Vinyals & Quoc V. Le (2014) — *[Sequence to Sequence Learning with Neural Networks](../topics/02-sequence-modeling-and-rnns/04_Seq2Seq-Learning-2014.md)* ([arXiv:1409.3215](https://arxiv.org/abs/1409.3215))

### 3. Attention & Transformers
* [ ] **#1** — Alexander Rush et al. / Harvard NLP (2018) — *[The Annotated Transformer](../topics/03-attention-and-transformers/03_Annotated-Transformer-2018.md)* ([Guide](https://nlp.seas.harvard.edu/annotated-transformer/))
* [ ] **#14** — Ashish Vaswani et al. (2017) — *[Attention Is All You Need](../topics/03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md)* ([arXiv:1706.03762](https://arxiv.org/abs/1706.03762))
* [ ] **#15** — Dzmitry Bahdanau, Kyunghyun Cho & Yoshua Bengio (2014) — *[Neural Machine Translation by Jointly Learning to Align and Translate](../topics/03-attention-and-transformers/01_Bahdanau-Attention-NMT-2014.md)* ([arXiv:1409.0473](https://arxiv.org/abs/1409.0473))

### 4. Vision, Speech & Multimodal Perception
* [ ] **#27** — Andrej Karpathy, Fei-Fei Li & Justin Johnson (Stanford) — *[CS231n: Convolutional Neural Networks for Visual Recognition](../topics/04-vision-speech-and-perception/01_CS231n-CNNs-for-Visual-Recognition.md)* ([Notes](https://cs231n.github.io/))
* [ ] **#8** — Alex Krizhevsky, Ilya Sutskever & Geoffrey E. Hinton (2012) — *[ImageNet Classification with Deep Convolutional Neural Networks (AlexNet)](../topics/04-vision-speech-and-perception/02_AlexNet-2012.md)* ([NeurIPS](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html))
* [ ] **#11** — Kaiming He, Xiangyu Zhang, Shaoqing Ren & Jian Sun (2015) — *[Deep Residual Learning for Image Recognition (ResNet)](../topics/04-vision-speech-and-perception/03_ResNet-2015.md)* ([arXiv:1512.03385](https://arxiv.org/abs/1512.03385))
* [ ] **#16** — Kaiming He, Xiangyu Zhang, Shaoqing Ren & Jian Sun (2016) — *[Identity Mappings in Deep Residual Networks (ResNet v2)](../topics/04-vision-speech-and-perception/04_Identity-Mappings-in-ResNets-2016.md)* ([arXiv:1603.05027](https://arxiv.org/abs/1603.05027))
* [ ] **#12** — Fisher Yu & Vladlen Koltun (2015) — *[Multi-Scale Context Aggregation by Dilated Convolutions](../topics/04-vision-speech-and-perception/05_Dilated-Convolutions-2015.md)* ([arXiv:1511.07122](https://arxiv.org/abs/1511.07122))
* [ ] **#22** — Dario Amodei, Bryan Catanzaro et al. (2015) — *[Deep Speech 2: End-to-End Speech Recognition in English and Mandarin](../topics/04-vision-speech-and-perception/06_Deep-Speech-2-2015.md)* ([arXiv:1512.02595](https://arxiv.org/abs/1512.02595))

### 5. Memory, Reasoning & Graphs
* [ ] **#13** — Justin Gilmer et al. (2017) — *[Neural Message Passing for Quantum Chemistry (MPNN)](../topics/05-memory-reasoning-and-graphs/02_Neural-Message-Passing-MPNN-2017.md)* ([arXiv:1704.01212](https://arxiv.org/abs/1704.01212))
* [ ] **#17** — Adam Santoro et al. (2017) — *[A Simple Neural Network Module for Relational Reasoning](../topics/05-memory-reasoning-and-graphs/03_Relation-Networks-2017.md)* ([arXiv:1706.01427](https://arxiv.org/abs/1706.01427))
* [ ] **#19** — Adam Santoro et al. (2018) — *[Relational Recurrent Neural Networks](../topics/05-memory-reasoning-and-graphs/04_Relational-RNNs-2018.md)* ([arXiv:1806.01822](https://arxiv.org/abs/1806.01822))
* [ ] **#21** — Alex Graves, Greg Wayne & Ivo Danihelka (2014) — *[Neural Turing Machines](../topics/05-memory-reasoning-and-graphs/01_Neural-Turing-Machines-2014.md)* ([arXiv:1410.5401](https://arxiv.org/abs/1410.5401))

### 6. Scaling, Systems & LLMs
* [ ] **#10** — Yanping Huang et al. (2018) — *[GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism](../topics/06-scaling-systems-and-llms/01_GPipe-2018.md)* ([arXiv:1811.06965](https://arxiv.org/abs/1811.06965))
* [ ] **#23** — Jared Kaplan et al. (2020) — *[Scaling Laws for Neural Language Models](../topics/06-scaling-systems-and-llms/02_Scaling-Laws-for-Neural-Language-Models-2020.md)* ([arXiv:2001.08361](https://arxiv.org/abs/2001.08361))
* [ ] **#29** *(Companion)* — Tom B. Brown et al. (2020) — *[Language Models are Few-Shot Learners (GPT-3)](../topics/06-scaling-systems-and-llms/03_GPT-3-Few-Shot-Learners-2020.md)* ([arXiv:2005.14165](https://arxiv.org/abs/2005.14165))
* [ ] **#30** *(Companion)* — Jordan Hoffmann et al. (2022) — *[Training Compute-Optimal Large Language Models (Chinchilla)](../topics/06-scaling-systems-and-llms/04_Chinchilla-Compute-Optimal-LLMs-2022.md)* ([arXiv:2203.15556](https://arxiv.org/abs/2203.15556))

### 7. Generative Models & Diffusion
* [ ] **#18** — Xi Chen, Diederik P. Kingma, Ilya Sutskever et al. (2016) — *[Variational Lossy Autoencoder (VLAE)](../topics/07-generative-models-and-diffusion/01_Variational-Lossy-Autoencoder-2016.md)* ([arXiv:1611.02731](https://arxiv.org/abs/1611.02731))

---

[← Back to Repository Home](../README.md)
