---
title: "Chapter 1 — Introduction to Building AI Applications with Foundation Models"
book: "[[AI Engineering - MOC|AI Engineering]]"
chapter: 1
tags: [book-notes, ai-engineering, foundation-models, llm]
status: done
---

# Chapter 1 — Introduction to Building AI Applications with Foundation Models

> [!cite] Source reference
> *AI Engineering: Building Applications with Foundation Models* — Chip Huyen. Chapter 1: "Introduction to Building AI Applications with Foundation Models." Source: user's uploaded PDF (O'Reilly Media, 2025, ISBN 978-1-098-16630-4).

> [!summary] One-line takeaway
> AI engineering is the discipline of building applications on top of someone else's already-trained foundation model, and it exists because self-supervised training let language models scale into general-purpose, multimodal systems that anyone can now adapt with a prompt instead of a training run.

## Why this matters
This is the overview chapter the rest of the book stands on. It defines the vocabulary (language model, foundation model, AI engineering) every later chapter assumes, and it frames the book's central comparison: AI engineering versus traditional ML engineering. Every subsequent chapter — evaluation (3, 4), prompting (5), RAG/agents (6), finetuning (7), dataset engineering (8), inference optimization (9), and architecture (10) — is one of the layers this chapter sketches at a high level.

## Direct quotes from the source
> [!quote] On why this moment is different
> "In short, the demand for AI applications has increased while the barrier to entry for building AI applications has decreased. This has turned AI engineering—the process of building applications on top of readily available models—into one of the fastest-growing engineering disciplines."

> [!quote] On the probabilistic nature of language models
> "It's important to note that completions are predictions, based on probabilities, and not guaranteed to be correct. This probabilistic nature of language models makes them both so exciting and frustrating to use."

> [!quote] On the real difficulty curve of shipping AI products
> "In the paper UltraChat, Ding et al. (2023) shared that 'the journey from 0 to 60 is easy, whereas progressing from 60 to 100 becomes exceedingly challenging.'"[^1]

> [!quote] On what actually changed versus ML engineering
> "AI engineering differs from ML engineering in that it's less about model development and more about adapting and evaluating models."

> [!quote] On product defensibility under foundation models
> "The low entry barrier is both a blessing and a curse. If something is easy for you to build, it's also easy for your competitors."

## The chapter in full (so you never need to go back to the source)

### The rise of AI engineering
Huyen opens by naming the defining fact of post-2020 AI: scale. Models behind ChatGPT, Gemini, and Midjourney now consume a meaningful share of the world's electricity and risk exhausting publicly available internet text. Scaling up models has two consequences: models get more capable (more applications become possible), and training them requires data, compute, and talent only a handful of organizations can afford. This produced **model as a service** — a few organizations train models and rent access to everyone else via API. The result: demand for AI applications rose while the barrier to building them fell, and "AI engineering" — building applications on top of already-available models — became one of the fastest-growing engineering disciplines. This is distinct from traditional ML engineering, which still powered applications like product recommendations, fraud detection, and churn prediction long before LLMs.

**From language models to large language models.** A language model encodes statistical information about a language: how likely a word is given a context (e.g., "My favorite color is ___" should predict "blue" over "car"). This statistical idea predates computers — Sherlock Holmes decoded stick-figure ciphers using English letter frequency in the 1905 story "The Adventure of the Dancing Men," and Claude Shannon formalized language statistics (including entropy) in his 1951 paper "Prediction and Entropy of Printed English" during WWII codebreaking work.

The basic unit of a language model is the **token** — a character, word, or part of a word (e.g., "-tion"), depending on the model. GPT-4 splits "I can't wait to build AI applications" into nine tokens (Figure 1-1), splitting "can't" into "can" and "'t". For GPT-4, one token ≈ ¾ of a word, so 100 tokens ≈ 75 words. The **vocabulary** is the full set of tokens a model knows — Mixtral 8x7B's vocabulary is 32,000 tokens, GPT-4's is 100,256. Tokens (rather than characters or whole words) are used for three reasons: (1) they let the model decompose words into meaningful pieces ("cooking" → "cook" + "ing"), (2) fewer unique tokens than unique words shrinks vocabulary size and improves efficiency, and (3) tokens let the model handle made-up or unknown words by splitting them ("chatgpting" → "chatgpt" + "ing").

There are two families of language model, distinguished by what context they can use to predict a token (Figure 1-2):
- **Masked language model** — predicts missing tokens anywhere in a sequence using context from both directions (fill-in-the-blank). BERT (Devlin et al., 2018) is the canonical example. Used today for non-generative tasks: sentiment analysis, text classification, and tasks needing full bidirectional context like code debugging.
- **Autoregressive language model** — predicts only the next token, using only preceding tokens (sometimes called "causal"). This is the dominant architecture for text generation today and is what "language model" means for the rest of the book unless stated otherwise.

A language model is, in essence, a **completion machine**: given a prompt, it tries to complete it (e.g., prompt "To be or not to be" → completion ", that is the question."). Completions are predictions, not guarantees — this probabilistic nature is both the appeal and the frustration of working with these models (explored further in Chapter 2). Despite its simplicity, completion is powerful enough to frame translation, summarization, coding, math, and classification (e.g., "Is this email likely spam? ... Answer:" → "Likely spam" turns a language model into a spam classifier). But completion is not the same as conversation — a completion machine asked a question may just continue with another question rather than answering it; "Post-Training" (p. 78) covers how models are made to respond appropriately.

**Self-supervision** is the mechanism that let language models scale past other ML approaches. Most ML algorithms (object detection, recommenders, forecasting) require **supervision**: labeled data, which is expensive and slow to produce. AlexNet (Krizhevsky et al., 2012), which started the deep learning revolution, was trained on 1 million hand-labeled ImageNet images across 1,000 categories — at roughly 5¢/image that's $50,000 just for ImageNet, and scaling to 1 million categories would cost roughly $50 million. Some labeling tasks (identifying everyday objects) are cheap; others (English-to-Latin translation, cancer detection in CT scans) are prohibitively expensive.

**Self-supervision** sidesteps this: the model infers its own labels from the input. Language modeling is naturally self-supervised because each sequence supplies both the context and the label (the next token to predict). The sentence "I love street food." alone yields six training samples (context → next token): `<BOS>` → I; `<BOS>, I` → love; `<BOS>, I, love` → street; and so on through to the end-of-sequence marker `<EOS>` (Table 1-1 in the book). `<BOS>`/`<EOS>` are special tokens marking sequence boundaries; `<EOS>` matters because it tells the model when to stop generating — "similar to how it's important for humans to know when to stop talking," as the book's footnote puts it. Self-supervision is distinct from **unsupervised learning**: self-supervision still infers labels from data, whereas unsupervised learning uses no labels at all. Because raw text is abundant (books, blogs, articles, Reddit), self-supervision let language models scale into **large** language models (LLMs) — though "large" is a moving target: GPT (June 2018) had 117M parameters and was "large"; GPT-2 (Feb 2019, 1.5B parameters) made 117M look small; as of the book's writing, 100B+ parameters counts as large. A **parameter** is a variable inside the model updated during training (sometimes split into weights and biases, though "weights" is now used loosely for all parameters). Larger models need more data because they have more capacity to learn — training a large model on a small dataset wastes compute without exceeding what a smaller model could already achieve on that data.

**From large language models to foundation models.** Pure text models are limited — humans perceive the world through vision, hearing, touch, and more, so AI needs to go beyond text to operate in the real world. Models like GPT-4V and Claude 3 can process images and text; some handle video, 3D assets, even protein structures. OpenAI's GPT-4V system card (2023) called additional modalities "a key frontier in AI research." Models spanning modalities are better called **foundation models** than "LLMs" — the word "foundation" signals both their importance and that they can be built upon for many purposes. This book uses "foundation models" to mean both large language models and **large multimodal models (LMMs)**.

Foundation models broke with the historical structure of AI research, which was long divided by data modality: NLP handled only text, computer vision handled only images, speech models handled STT/TTS. A model handling more than one modality is **multimodal**; a generative multimodal model is an **LMM**. Where a language model predicts the next token conditioned only on text tokens, a multimodal model conditions on both text and image (or other modality) tokens (Figure 1-3).

Multimodal models scale via self-supervision too — OpenAI's CLIP (2021) used **natural language supervision**: instead of manual labels, they mined 400 million naturally co-occurring (image, text) pairs from the internet — 400× larger than ImageNet, at no manual labeling cost. This let CLIP generalize to many image classification tasks without additional training. Note CLIP is **not generative** — it's an **embedding model**, trained to produce joint embeddings for text and images (embeddings = vectors capturing meaning; detailed in "Introduction to Embedding," p. 134). Embedding models like CLIP underlie generative multimodal models such as Flamingo, LLaVA, and Gemini.

Foundation models also mark the shift from **task-specific** to **general-purpose** models. Previously, a sentiment-analysis model couldn't do translation and vice versa. Foundation models, by scale and training approach, do a wide range of tasks reasonably well out of the box (Figure 1-4 shows the task diversity in the Super-NaturalInstructions benchmark, Wang et al., 2022) — but you can still adapt a general-purpose model to maximize performance on one specific task, e.g., generating on-brand product descriptions for a retailer via **prompt engineering** (crafted instructions and examples), **retrieval-augmented generation / RAG** (connecting the model to a database, e.g., of customer reviews), or **finetuning** (further training on a dataset of high-quality examples). These three — prompt engineering, RAG, finetuning — are the book's central adaptation techniques. Adapting an existing model is far cheaper than building one from scratch (ten examples and a weekend versus a million examples and six months), though task-specific models retain real advantages (smaller, faster, cheaper) — the classic **build-or-buy** decision every team must make for itself.

**From foundation models to AI engineering.** People have built AI applications on traditional ML for over a decade (ML engineering / MLOps). AI engineering is new because it **leverages** existing models rather than **developing** them. Three factors together create ideal conditions for AI engineering's rapid growth:
1. **General-purpose AI capabilities** — foundation models don't just do existing tasks better, they do *more* tasks, including ones nobody anticipated, massively expanding the addressable user base and applications (writing, image/video generation, data synthesis, code generation).
2. **Increased AI investment** — ChatGPT's success triggered a surge in VC and enterprise investment. Goldman Sachs Research estimated AI investment could approach $100B in the US and $200B globally by 2025. FactSet found one in three S&P 500 companies mentioned AI in Q2-2023 earnings calls, 3× the prior year (Figure 1-5), and WallStreetZen found AI-mentioning companies saw larger stock gains (4.6% vs. 2.4%) — though causation versus correlation is unclear. One practitioner, Matt Ross (Scribd), told Huyen that AI costs for his use cases fell two orders of magnitude from April 2022 to April 2023.
3. **Low entrance barrier** — the model-as-service approach (APIs) removes the need to host/serve your own model infrastructure, and AI itself can write code and be instructed in plain English, letting people without software engineering backgrounds build applications. Within two years, four open source AI tools (AutoGPT, Stable Diffusion WebUI, LangChain, Ollama) out-starred Bitcoin on GitHub and are on pace to surpass React/Vue (Figure 1-6). A LinkedIn survey (Aug 2023) found professionals adding "Generative AI"/"ChatGPT"/"Prompt Engineering" to their profiles grew 75%/month on average.

**Why "AI engineering" as a term?** Huyen explains her terminology choice directly: not "ML engineering," because working with foundation models differs enough from traditional ML to need its own term (though ML engineering remains the umbrella term for both). Not any "-Ops" variant (MLOps, LLMOps, AIOps), because the emphasis is on *engineering* (tweaking/adapting models), not operations. She surveyed 20 practitioners building on foundation models about what term they'd use; most said "AI engineering," so she went with the people.

### Foundation model use cases
Cataloguing use cases is hard because surveys categorize differently: AWS uses three enterprise buckets (customer experience, employee productivity, process optimization); a 2024 O'Reilly survey used eight (programming, data analysis, customer support, marketing copy, other copy, research, web design, art); Deloitte categorizes by value capture (cost reduction, process efficiency, growth, innovation); Gartner adds "business continuity" (7% of 2,500 surveyed executives in 2023 cited this — i.e., adopt or risk going out of business).

Eloundou et al. (2023) measured occupational "exposure" to AI — a task is exposed if AI can cut the time to complete it by ≥50%; an occupation's exposure % is the share of its tasks that are exposed. Fully-exposed-ish occupations (Table 1-2): interpreters/translators, tax preparers, writers, web designers, mathematicians, financial quantitative analysts (several hit 100% under one exposure definition). Unexposed occupations: cooks, stonemasons, athletes. 15 occupations were labeled "fully exposed" by human annotators.

Huyen's own research: 50 companies interviewed plus 100+ case studies for enterprise use cases; 205 open source AI applications with ≥500 GitHub stars for consumer use cases. She grouped use cases into eight categories (Table 1-3), each with consumer and enterprise examples:

| Category | Consumer examples | Enterprise examples |
|---|---|---|
| Coding | Coding | Coding |
| Image and video production | Photo/video editing, design | Presentations, ad generation |
| Writing | Email, social media/blog posts | Copywriting/SEO, reports/memos/design docs |
| Education | Tutoring, essay grading | Employee onboarding, upskilling |
| Conversational bots | General chatbot, AI companion | Customer support, product copilots |
| Information aggregation | Summarization, talk-to-your-docs | Summarization, market research |
| Data organization | Image search, memex | Knowledge management, document processing |
| Workflow automation | Travel/event planning | Data extraction/entry/annotation, lead generation |

Applications can span multiple categories (a companion bot that also aggregates information). Figure 1-7 shows use-case distribution across the 205 open source repos — low shares for education/data-organization/writing don't mean low popularity, just that those are less often open-sourced (more likely enterprise-internal). A 2024 a16z Growth report found companies deploy internal-facing applications (knowledge management) faster than external-facing ones (customer support chatbots) (Figure 1-8), because internal tools build AI expertise while limiting data-privacy/compliance/failure risk; similarly, close-ended tasks like classification are easier to evaluate and lower-risk than open-ended ones.

Per-category detail the book walks through:
- **Coding** — the single most popular use case in surveys, partly because early AI engineers are themselves coders. GitHub Copilot crossed $100M ARR within two years of launch; AI coding startups Magic ($320M) and Anysphere/Cursor ($60M) both raised in August 2024; gpt-engineer and screenshot-to-code each hit 50,000 GitHub stars within a year. Specific coding sub-tasks: extracting structured data from web pages/PDFs (AgentGPT), English-to-code (DB-GPT, SQL Chat, PandasAI), screenshot-to-code (draw-a-ui), cross-language translation (GPT-Migrate, AI Code Translator), documentation (Autodoc), test generation (PentestGPT), commit messages (AI Commits). Opinions diverge sharply on whether AI will fully automate software engineering: NVIDIA's Jensen Huang predicts AI replaces human engineers (and that kids shouldn't bother learning to code); AWS CEO Matt Garman (in a leaked recording) said most developers will stop coding, though their jobs will change rather than disappear; many engineers believe they personally won't be replaced, for both technical and emotional reasons. McKinsey found AI roughly doubles developer productivity on documentation and boosts code-generation/refactoring productivity 25–50%, with minimal gains on highly complex tasks (Figure 1-9); practitioners report AI is noticeably better at frontend than backend work.
- **Image and video production** — Midjourney (image), Adobe Firefly (photo editing), Runway/Pika Labs/Sora (video). Midjourney hit $200M ARR at 18 months old. By Dec 2023, half of the top 10 free Graphics & Design apps on the Apple App Store had "AI" in their name. AI-generated LinkedIn/social headshots are now mainstream (contrast: Facebook banned AI-generated profile photos in 2019 for safety reasons). Enterprise ad/marketing use: generating promotional assets directly, brainstorming for human iteration, A/B-testing ad variants, seasonal/location-based image edits (e.g., adding snow for winter). Enterprises spend ~11% of budget on marketing on average, so automation there yields large absolute savings.
- **Writing** — AI has long aided writing (autocorrect, autocomplete). An MIT study (Noy and Zhang, 2023) gave 453 college-educated professionals occupation-specific writing tasks, randomly exposing half to ChatGPT: average time fell 40%, output quality rose 18%, and the gap narrowed between workers (more benefit for those less naturally inclined to write); those exposed were 2× as likely to use it on the job two weeks later and 1.6× two months later. Consumer uses: tone-softening emails, bullet-points-to-paragraphs, AI-assisted books (including interactive, reader-preference-driven plots; a children's app that targets stories at words a child struggles with). Enterprise uses: performance reports, cold outreach, ad copy, product descriptions (HubSpot, Salesforce). Abuse cases: the New York Times (2023) reported Amazon flooded with shoddy AI-generated travel guidebooks with fabricated author bios and reviews; AI is unusually good at SEO (likely because it trains on SEO-optimized internet text), fueling content farms — NewsGuard (June 2023) found ~400 ads from 141 brands on junk AI-content sites, one of which produced 1,200 articles/day.
- **Education** — OpenAI's Discord floods with homework complaints whenever ChatGPT goes down. NYC Public Schools and LA Unified both banned then quickly reversed ChatGPT bans. Potential uses: textbook summarization, personalized lecture plans, format adaptation (read-aloud for auditory learners, animal-themed visuals, math-to-code translation), language-learning roleplay. Pajak and Bicknell (Duolingo, 2022) found AI benefits all four stages of course creation but helps most with **lesson personalization** (Figure 1-10). AI can generate and grade quizzes, serve as a debate partner, and (per Khan Academy) power teaching assistants for students and course assistants for teachers; one teacher assigns students to find/correct mistakes in AI-generated essays. Disruption case: Chegg's share price fell from $28 (ChatGPT's Nov 2022 launch) to $2 (Sept 2024) as students turned to AI instead.
- **Conversational bots** — versatile: information lookup, explanation, brainstorming, companionship/therapy, personality emulation (including "digital girlfriends/boyfriends," now surprisingly popular). Park et al. (2023) used bot societies to study social dynamics in simulation. Enterprise: customer support bots (cost savings + faster response than humans), product copilots guiding users through complex tasks (insurance claims, taxes, policy lookup). Non-text interfaces: voice assistants (Google Assistant, Siri, Alexa — the book notes it's surprising how slowly Apple/Amazon added generative AI to these), 3D conversational agents increasingly common in games/retail/marketing, e.g., smart NPCs (NVIDIA demos of Inworld, Convai) that give games like The Sims and Skyrim much richer dialogue than traditional scripted NPCs.
- **Information aggregation** — Salesforce's 2023 Generative AI Snapshot Research found 74% of generative AI users use it to distill complex ideas/summarize. Consumer: talk-to-your-docs (contracts, disclosures, papers), website/research summarization. Enterprise: Instacart's internal prompt marketplace found its most popular template, "Fast Breakdown," summarizes meetings/emails/Slack into facts + open questions + action items, auto-inserted into project trackers. Also used for competitive/customer intelligence.
- **Data organization** — unstructured/semistructured data (photos, videos, logs, PDFs, contracts) keeps growing and needs to stay searchable. AI auto-generates image/video descriptions and matches text queries to visuals (Google Photos surfaces results this way; Google Image Search can even generate an image if no match exists). AI is also strong at data analysis: writing visualization code, spotting outliers, forecasting revenue. Enterprise extraction use cases range from simple (credit cards, driver's licenses, receipts, email signatures) to complex (contracts, reports, charts); the intelligent document processing (IDP) industry is estimated to reach $12.81B by 2030 at 32.9%/year growth.
- **Workflow automation** — consumer: booking restaurants, refund requests, trip planning, form-filling. Enterprise: lead management, invoicing, reimbursements, customer-request handling, data entry. A particularly notable loop: using AI to synthesize training data (including human-in-the-loop label improvement) to improve the models themselves (detailed in Chapter 8). Tasks requiring external tool access (looking up a phone number, making a call, adding a calendar event) are handled by **agents** — AI that plans and uses tools — a topic the book calls "central" to Chapter 6, noting current interest "borders on obsession" but isn't unwarranted given the productivity upside.

### Planning AI applications
Before building, ask **why** you're building this application. The book frames reasons as risk levels, high to low:
1. **Existential risk** — competitors with AI could make you obsolete (7% of Gartner's 2023 survey of 2,500 executives cited "business continuity"); especially common in document processing (financial analysis, insurance) and creative work (advertising, web/image production). The "GPTs are GPTs" exposure study (Eloundou et al., 2023) helps gauge which industries face this.
2. **Opportunity cost** — missing profit/productivity gains (cheaper user acquisition via better copy, better retention via support/personalization, better sales/internal-comms/market-research).
3. **Hedge against uncertainty** — unsure where AI fits yet, but unwilling to be left behind (cautionary examples: Kodak, Blockbuster, BlackBerry waited too long); this is R&D-department territory at larger companies, though smaller startups often can't afford dedicated "look around" headcount.

Once motivated, decide **build versus buy**. If AI is existential to your business, in-house development may be warranted; if it's about boosting profit/productivity, buying (using existing tools) often saves time and money.

**The role of AI and humans in the application** draws on an Apple framework with three axes:
- **Critical vs. complementary** — would the app work at all without AI? (Face ID needs facial recognition to function at all; Gmail still works without Smart Compose.) The more critical AI is, the higher the bar for accuracy/reliability, since users tolerate AI mistakes more readily when AI is not core to the product.
- **Reactive vs. proactive** — reactive responds to a user action (a chatbot); proactive surfaces unprompted (Google Maps traffic alerts). Reactive features usually need to be fast (an event just happened); proactive features can be precomputed, so latency matters less, but because users didn't ask for them, low quality reads as intrusive/annoying — a higher quality bar.
- **Dynamic vs. static** — dynamic features update continuously with feedback (Face ID adapting as a face changes, or per-user continual finetuning/personalization like ChatGPT's memory feature); static features update only on a periodic model refresh (object detection in Google Photos, updated only when the app itself is upgraded).

Also decide the degree of **human-in-the-loop** involvement: does AI assist humans (suggesting responses for agents to use), triage (handle simple requests, route complex ones to humans), or act autonomously end-to-end? Microsoft (2023) frames this as **Crawl-Walk-Run**: Crawl = human involvement mandatory; Walk = AI interacts directly with internal employees; Run = increased automation, potentially including direct AI-to-external-user interaction. The appropriate stage shifts over time as system quality improves — e.g., once AI-suggested responses are accepted verbatim by human agents 95% of the time for simple requests, you might let AI handle those requests directly.

**AI product defensibility** matters because low entry barriers cut both ways — easy for you to build is easy for competitors too. Building "on top of" foundation models means providing a thin layer over someone else's capability; if the underlying model's capabilities expand to subsume your layer, your product risks obsolescence (the hypothetical of a PDF-parsing app built on the assumption that ChatGPT can't parse PDFs well). Even then, a layer targeted at users who want to self-host open source models can retain a reason to exist. Among the three classic competitive-advantage types — technology, data, distribution — foundation models commonize technology across competitors, and distribution advantage tends to favor incumbents (one VC anecdote: a startup whose whole product could be replicated as a Google Docs/Microsoft Office feature by three engineers in two weeks). Data advantage is more nuanced: incumbents often have more existing data, but a startup that reaches market first and accumulates usage data (even just behavioral signal, not training data directly) can build a genuine data moat ("data flywheel" came up constantly in the author's interviews). Historical precedent for "feature, not product" risk being overcome: Calendly (could've been a Google Calendar feature), Mailchimp (Gmail feature), Photoroom (Google Photos feature) all became standalone successful companies by building something bigger incumbents initially overlooked.

**Setting expectations** means defining success metrics up front, tied to business impact (e.g., for a support chatbot: % of messages automated, volume increase enabled, response-time reduction, labor hours saved) plus customer satisfaction tracking (detailed in "User Feedback," p. 474) — automating more messages doesn't guarantee happier users. Define a **usefulness threshold** — how good the system must be before shipping — across quality metrics, latency metrics (TTFT = time to first token, TPOT = time per output token, total latency — "acceptable" depends on the use case; beating a human median response time of an hour may already be good enough), cost metrics (cost per inference request), and other metrics (interpretability, fairness).

**Milestone planning** starts from evaluating existing off-the-shelf models — the stronger they already are on your task, the less additional work remains (if a goal is automating 60% of support tickets and an off-the-shelf model already hits 30%, the remaining gap is smaller than starting from zero). Expect goals to shift after evaluation — sometimes the resources needed exceed the potential return, and the project should be abandoned. Plan explicitly for the **last-mile challenge**: a good demo is deceptively easy, and a good demo doesn't promise a good product — "the journey from 0 to 60 is easy, whereas progressing from 60 to 100 becomes exceedingly challenging" (Ding et al., 2023, UltraChat paper). LinkedIn (2024) reported reaching 80% of their target experience in one month, which led them to badly underestimate the four additional months needed to reach 95% — with much of that time consumed by polishing product rough edges and fighting hallucinations; each subsequent 1% gain got slower and more discouraging to achieve.

**Maintenance** must account for AI's unusually fast pace of change. Many changes help (longer context windows, better outputs, faster/cheaper inference — Figure 1-11 shows inference cost falling while MMLU performance rises, 2022–2024) but even good changes create friction, requiring continuous cost-benefit reassessment: a model you build in-house because it's cheaper than paying a provider might become the expensive option three months later when the provider halves prices; a third-party vendor you build around might go out of business. Some changes are easier to absorb (API convergence across providers makes swapping models easier, though each model's quirks still require workflow/prompt/data adjustments — hence the importance of versioning and evaluation infrastructure). Some are harder: regulatory change (GDPR compliance was estimated to cost businesses $9 billion; the 2023 US Executive Order on compute export restrictions shows how overnight a GPU supply chain can be disrupted). Some changes can be fatal to a business: evolving IP law around AI-and-training-data means IP-heavy companies (e.g., game studios) are often wary of building on models trained on others' data, fearing future IP disputes.

### The AI engineering stack
AI engineering grew out of ML engineering, and many companies simply fold it into existing ML teams (Figure 1-12 shows LinkedIn job postings blending the two, Dec 2023); others create distinct AI engineering roles (Figure 1-13). Either way, the roles overlap substantially — existing ML engineers can add AI engineering skills, and people are also entering with no prior ML background at all.

There are **three layers** to any AI application stack (Figure 1-14):
1. **Application development** — providing the model good prompts and necessary context; requires rigorous evaluation and good interfaces. This is the layer that's seen the most action and fastest evolution over the last two years.
2. **Model development** — tooling for modeling, training, finetuning, and inference optimization; because data is central here, this layer also includes dataset engineering; also requires rigorous evaluation.
3. **Infrastructure** — model serving, data/compute management, monitoring (the bottom of the stack).

Huyen's own March 2024 analysis of GitHub repos with ≥500 stars found 920 AI-related repositories (Figure 1-15 shows cumulative growth per category, month over month); the data shows a sharp 2023 jump concentrated in **applications** and **application development**, with infrastructure growing comparatively little — expected, since core infrastructural needs (resource management, serving, monitoring) don't fundamentally change just because the model on top changed. This supports the chapter's broader claim: much of what ML engineers learned over the last decade (mapping business metrics to ML metrics, systematic experimentation, making models faster/cheaper, setting up feedback loops) remains directly applicable, even as foundation models add new layers of innovation on top.

**AI engineering versus ML engineering** differs in three major ways:
1. You use someone else's already-trained model instead of training your own — less emphasis on modeling/training, more on **model adaptation**.
2. Foundation models are bigger, more compute-hungry, and higher-latency than traditional ML models, increasing the importance of efficient training/inference and demand for engineers comfortable with GPUs and large compute clusters (one Fortune 500 head of AI told Huyen his team knows how to work with 10 GPUs but not 1,000).
3. Foundation models produce **open-ended** outputs — flexible across tasks but much harder to evaluate, making evaluation a substantially bigger problem in AI engineering.

**Model adaptation** splits into two categories by whether model weights change:
- **Prompt-based techniques** (prompt engineering) — adapt via instructions/context, no weight updates; easier to start, needs less data, lets you cheaply experiment across many models to find an unexpectedly good fit; may be insufficient for complex tasks or strict performance requirements.
- **Finetuning** — updates model weights directly; more complex, needs more data, but can meaningfully improve quality/latency/cost, and enables things prompting alone cannot (e.g., adapting to a genuinely new task the model never saw in training).

**Model development's three responsibilities** (evaluation is covered under application development below, since most readers meet it there first):
- **Modeling and training** — architecture design, training, finetuning (tools: TensorFlow, Hugging Face Transformers, PyTorch). Requires ML knowledge (algorithm families, architectures, gradient descent, loss functions, regularization) — though with foundation models, this is now "nice-to-have," not "must-have," for building applications (a claim the book flags as disputed by many practitioners). A callout box clarifies terminology: **training** always changes weights, but not all weight changes are training (quantization changes weight values but isn't training). **Pre-training** = training from scratch with randomly initialized weights (often text completion for LLMs; the most resource-intensive step by far — up to 98% of InstructGPT's total compute/data went to pre-training; mistakes here are costly and slow to recover from, making this a rare, highly compensated specialty). **Finetuning** = continuing to train an already-trained model, typically needing far fewer resources than pre-training since the model already carries pre-training knowledge. **Post-training** is conceptually the same process as finetuning but the term is usually reserved for what model *developers* do before release (e.g., OpenAI post-training a model to follow instructions better), while "finetuning" describes what application *developers* do afterward to adapt a (possibly already post-trained) model to their own needs. The book also flags a common misuse: calling prompt engineering "training" (e.g., a journalist describing feeding childhood journal entries into ChatGPT as "training" it) is colloquially understandable but technically incorrect — no weights changed.
- **Dataset engineering** — curating, generating, and annotating data. Traditional ML is mostly close-ended (output drawn from predefined values, e.g., spam/not-spam) and tabular; foundation models are open-ended (annotating "write an essay" is much harder than annotating "is this spam?") and work with unstructured data, shifting the work toward deduplication, tokenization, context retrieval, and quality control (removing sensitive/toxic content) rather than classic feature engineering (detailed in Chapter 8). Data volume needed scales: training-from-scratch > finetuning > prompt engineering.
- **Inference optimization** — making models faster/cheaper. Always mattered, but foundation models' autoregressive, token-by-token generation (if one token takes 10ms, a 100-token output takes a full second, longer outputs longer still) makes hitting the ~100ms latency users expect from typical internet apps an active, hard subfield (Table 1-4 in the book summarizes how modeling/training, dataset engineering, and inference optimization each shift in relative importance moving from traditional ML to foundation models; techniques like quantization, distillation, and parallelism are covered in Chapters 7–9).

**Application development's three responsibilities** (Table 1-6 summarizes importance shifts: AI interface goes from "less important" to "important," prompt engineering from "not applicable" to "important," evaluation from "important" to "more important"):
- **Evaluation** — needed throughout adaptation: to select models, benchmark progress, decide deployment readiness, and catch production issues/opportunities. Harder with foundation models because open-ended tasks (chatbots) have no exhaustive set of ground-truth answers to compare against, unlike close-ended tasks (fraud detection) where a wrong output is unambiguous. The variety of adaptation techniques compounds this: a system evaluated with one technique can look very different with another. Illustrative case: when Google launched Gemini (Dec 2023), it claimed to beat ChatGPT on MMLU — but Gemini was evaluated with CoT@32 (32 chain-of-thought examples shown) versus ChatGPT's 5-shot prompting; under matched 5-shot conditions, ChatGPT actually performed better (Table 1-5) — Gemini Ultra's reported MMLU score moved from 83.7% (5-shot) to 90.04% (CoT@32) purely from the prompting technique change, with no model change at all.
- **Prompt engineering and context construction** — getting desired behavior from input alone, no weight changes; includes giving the model necessary context/tools, and for long, complex tasks, memory management so the model can track history (Chapter 5 covers prompting; Chapter 6 covers context construction).
- **AI interface** — before foundation models, only resource-rich organizations built AI applications, usually embedded in their own products (fraud detection inside Stripe/Venmo/PayPal; recommenders inside Netflix/TikTok/Spotify). Now anyone can ship standalone products (ChatGPT, Perplexity) or plug-ins/integrations (Copilot in VSCode, Grammarly as a browser extension, Midjourney via web app or Discord). Interface surfaces proliferating: standalone web/desktop/mobile apps (often built with Streamlit, Gradio, Plotly Dash), browser extensions, chat-app bots (Slack, Discord, WeChat, WhatsApp), and platform APIs (VSCode, Shopify, Microsoft 365) that let developers and, increasingly, **agents** integrate AI as plug-ins (Chapter 6). Beyond chat, interfaces can be voice-based or embodied (AR/VR). New interfaces also change feedback collection: conversational interfaces make it easy for users to *give* natural-language feedback but harder to *extract* structured signal from it (Chapter 10).

**AI engineering versus full-stack engineering.** The growing weight of interface work pulls AI engineering closer to full-stack development, and AI tooling is shifting to attract frontend engineers — traditionally Python-centric ML tooling now also offers JavaScript APIs (LangChain.js, Transformers.js, OpenAI's Node library, Vercel's AI SDK). Full-stack engineers bring a real advantage: turning ideas into demos and iterating on feedback fast. Traditional ML engineering sequences data-gathering-and-training first, product last; with foundation models, it's now possible to build the product first and only invest in data/models once the product shows promise (Figure 1-16, after Shawn Wang's "The Rise of the AI Engineer," 2023). Traditional ML and product development are often organizationally disjointed, with ML engineers rarely in product decisions; AI engineers, by contrast, tend to be far more embedded in product decisions.

### Chapter summary (the author's own close)
The chapter had two goals: explain why AI engineering emerged (foundation models enabled by self-supervised scaling), and sketch the process of building on top of them. It traced language models → LLMs (self-supervision) → foundation models (multimodality) → AI engineering (the discipline), covered the major consumer/enterprise use-case patterns, argued that whether to build an application at all is a frequently-skipped but critical first question, and closed with how the AI stack differs from — while still substantially overlapping with — the traditional ML stack.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Token | The basic unit a language model operates on — a character, word, or word-piece |
| Vocabulary | The full set of tokens a model can use |
| Masked language model | Predicts missing tokens using bidirectional context (e.g., BERT) |
| Autoregressive language model | Predicts only the next token from preceding context; dominant for generation |
| Self-supervision | Labels inferred automatically from the input itself — no manual labeling needed |
| Foundation model | A large language or large multimodal model, general-purpose, adaptable to many tasks |
| LMM | Large multimodal model — a generative model spanning more than one data modality |
| CLIP | OpenAI's text-image embedding model trained via natural language supervision; not generative |
| Model as a service | Model developers expose models via API rather than requiring you to host them |
| AI engineering | Building applications on top of existing foundation models (vs. training your own) |
| Prompt engineering | Adapting a model's behavior via instructions/context, no weight changes |
| RAG | Supplementing a prompt with retrieved external data (e.g., a database) |
| Finetuning | Further training (updating weights of) a pre-trained model |
| Pre-training | Training a model from scratch (random weight initialization) |
| Post-training / finetuning | Continuing training on an already-trained model; "post-training" = done by model developers, "finetuning" = done by application developers |
| Build vs. buy | The decision to develop your own model/infra vs. use an existing provider's |
| Crawl-Walk-Run | Microsoft's framework for gradually increasing AI automation and reducing human-in-the-loop |
| TTFT / TPOT | Time to first token / time per output token — key latency metrics |
| Three layers of the AI stack | Application development, model development, infrastructure |
| Dataset engineering | Curating/generating/annotating data for training and adaptation |
| Inference optimization | Making trained models faster and cheaper to run |
| AI interface | The surface (chat, voice, plug-in, agent) through which users/systems reach the model |

## Explain it simply (the Feynman test)
Imagine a very advanced autocomplete. You type "My favorite color is" and it guesses "blue" because it has read an enormous amount of text and noticed that word tends to come next. That guessing machine is a language model. Now make the guessing machine big enough, and teach it to guess not just the next word in a sentence, but the next pixel in a picture or the next sound in audio too — now it is a "foundation model," because you can build lots of different things on top of it, the way you build different rooms on top of one foundation.

The clever trick that made these machines possible is that they do not need a teacher to label every example for them. If you give the model the sentence "I love pizza," it can hide the last word and practice guessing it, then check if it guessed right — that is its own teacher and its own student at once. Because every sentence ever written can be turned into this kind of practice, the model can practice on huge amounts of real text without anyone manually tagging it "this is about food" or "this is not about food." That is why these models got so big, so fast.

"AI engineering" simply means: someone else already built and trained this huge guessing machine (think of it like a powerful, general-purpose kitchen appliance someone else manufactured). Your job is not to build the appliance from raw metal — it is to figure out clever recipes (prompts), connect it to your pantry (your company's documents, via RAG), or send it back to the factory for a few custom tweaks (finetuning) so it makes exactly the dish your customers want.

## First-principles breakdown
**Central claim: "AI engineering" deserves to be treated as a genuinely different discipline from ML engineering, not just a rebrand.**

Decomposing this: the claim rests on an economic fact, not a technical one. Historically, the hard, scarce resource in building an ML-powered product was *model capability* — you had to collect data, choose an architecture, and train, because no sufficiently capable general model existed to borrow. Foundation models change what the scarce resource is: capability is now abundant and purchasable (as an API call), while the scarce resource shifts to *correctly directing, evaluating, and constraining* that capability for a specific, narrower use case. For this claim to hold, three underlying things must actually be true: (1) a small number of organizations really can produce models general enough to serve wildly different downstream tasks without per-task retraining — true, because self-supervision turns the entire internet's text (not a curated labeled dataset) into training signal, removing the scaling bottleneck that constrained task-specific supervised models; (2) adapting a general model (via prompting/RAG/finetuning) must be reliably cheaper than training a task-specific model from scratch for most tasks most teams care about — this is empirically supported in the chapter (ten examples and a weekend vs. a million examples and six months) but is a *current economic condition*, not an immutable law — it depends on inference costs, model-access pricing, and how much adaptation data a task actually needs; (3) evaluation of open-ended outputs must be a qualitatively harder problem than evaluating closed-ended outputs — this is genuinely structural (there is no finite ground-truth set for "write a good email"), not just a matter of degree, which is why the book elevates evaluation into its own multi-chapter problem rather than a subsection.

What's empirically grounded here versus anecdotal: the macro trends (GitHub star growth, S&P 500 earnings-call mentions, investment estimates) are real but are lagging indicators of hype and adoption, not proof that the underlying technical claim (adaptation beats bespoke training) holds for any *specific* team's task — Matt Ross's "two orders of magnitude" cost anecdote and the LinkedIn "80% in a month, four more months to 95%" anecdote are single data points standing in for a general pattern, not controlled studies.

Boundary condition this reveals: the "AI engineering is fundamentally different" claim weakens exactly where a task is (a) genuinely novel enough that no foundation model's pre-training distribution covers it, (b) so latency- or cost-sensitive that a small bespoke model beats a giant general one even after adaptation overhead, or (c) so safety/IP-sensitive that using someone else's trained-on-unknown-data model is unacceptable regardless of cost savings — in all three cases, the chapter's own logic (the "build vs. buy" and "defensibility" sections) quietly concedes that traditional ML engineering is still the right call, meaning "AI engineering" isn't a replacement discipline so much as a new *first option to check* before falling back to ML engineering.

## Visual representation

![Figure 1-2 — Autoregressive language model and masked language model](Images/Ch1-Figure-1-2-autoregressive-vs-masked-LM.png)
*Original book figure: autoregressive LMs predict using only previous-token context; masked LMs predict using surrounding (bidirectional) context.*

```mermaid
flowchart LR
    subgraph AR["Autoregressive LM"]
        A1["Why does the chicken cross the"] --> A2["Context: previous tokens only"] --> A3["[prediction]"]
    end
    subgraph MLM["Masked LM"]
        M1["Why does the ___"] --> M2["Context: surrounding tokens"]
        M3["___ cross the road"] --> M2
        M2 --> M4["[prediction]"]
    end
```

![Figure 1-14 — Three layers of the AI engineering stack](Images/Ch1-Figure-1-14-three-layers-ai-stack.png)
*Original book figure: Application development (AI interface, prompt engineering, context construction, evaluation) sits above Model development (inference optimization, dataset engineering, modeling & training, evaluation), which sits above Infrastructure (compute management, data management, serving, monitoring).*

```mermaid
flowchart TD
    A["Application development\nprompting · context · evaluation · interface"] --> B["Model development\nmodeling/training · dataset engineering · inference optimization"]
    B --> C["Infrastructure\nserving · data/compute mgmt · monitoring"]
    style A fill:#c0392b,color:#fff
    style B fill:#e67e22,color:#fff
    style C fill:#2980b9,color:#fff
```

```mermaid
flowchart TD
    Start["New AI application idea"] --> Q1{"Does AI pose an\nexistential risk if\nyou don't act?"}
    Q1 -- Yes --> Build["High priority: likely build in-house"]
    Q1 -- No --> Q2{"Clear profit/productivity\nopportunity?"}
    Q2 -- Yes --> BuyOrBuild["Evaluate build vs. buy;\noften cheaper to buy/adapt"]
    Q2 -- No --> Q3{"Unsure, but don't want\nto be left behind?"}
    Q3 -- Yes --> Explore["R&D / exploratory investment"]
    Q3 -- No --> Skip["Don't build it yet"]
```

![Figure 1-9 — AI developer-productivity gains by task complexity (McKinsey)](Images/Ch1-Figure-1-9-mckinsey-productivity.png)
*Shows AI boosting productivity most for simple tasks (documentation, code generation) and least for highly complex tasks.*

## Worked example — built directly in your vault
No runnable code is introduced in this overview chapter. What's built instead: `Claude Notes/Sources/AI Engineering/Images/` now holds 15 original figures extracted directly from the book's PDF (Figures 1-2 through 1-16; Figure 1-1's tokenization diagram is vector-drawn in the source file rather than a raster image, so it's represented here only via the Mermaid recreation and the worked description above).

## Real-world implementation guide
Use this chapter as a **pre-build checklist** before starting any AI feature at work, not just as background reading:
1. Write down, in one sentence, which of the three risk tiers (existential / opportunity / hedge) justifies building this now, rather than assuming "we should use AI" is self-justifying.
2. Decide and record, explicitly, whether this feature is critical-or-complementary, reactive-or-proactive, and dynamic-or-static — these three answers should directly drive your accuracy bar, your latency budget, and your personalization/update strategy, respectively.
3. Before writing any prompt or model code, write your usefulness threshold: the specific quality, latency, and cost numbers below which you will not ship.
4. Deliberately budget for the "60 to 100" phase — assume your working demo represents roughly 60% of the effort, not 90%, and plan timeline and headcount accordingly.
5. Write one sentence on your product's defensibility: if the foundation model you depend on absorbs your feature's core value next year, what's left of your product?

- [ ] Document the risk tier and role-of-AI answers for your current (or next) AI feature in a project note.
- [ ] Set explicit quality/latency/cost thresholds before your next AI feature ships.
- [ ] Revisit your last "quick AI demo" and estimate honestly how much of the 0→100 effort it actually represents.

## What the source doesn't tell you — community perspective (2025)
- Huyen herself concedes in later interviews that "AI engineer" vs. "ML engineer" remains genuinely fuzzy in practice — in the Matt Turck "MAD Podcast" interview (2025), she notes companies routinely give the same job title to people doing very different work, and that whether you need traditional ML knowledge to be a good AI engineer is "a big debate," with some practitioners entering the field "with absolutely no ML background because you can just do an API call."
- A chapter-by-chapter reader review (Alex Strick, January 2025) and several book reviews (Javarevisited, Tensorlabbet) generally confirm the chapter's framing holds up well a year-plus after publication, but note the fast-moving specific numbers (star counts, investment figures, ARR figures) age quickly — treat them as illustrative snapshots of 2023–2024, not current facts.
- One recurring practitioner observation not in the book: enterprises often run traditional ML teams and new generative-AI "tiger teams" in parallel rather than merging them, creating real organizational friction the chapter's "significant overlap" framing somewhat understates.
- Huyen's own "AI Engineering Stack" follow-up newsletter (with Gergely Orosz, 2025) extends this chapter's three-layer stack with more current, named tooling per layer — useful as a living companion to this chapter's necessarily point-in-time examples.

## Deeper commentary — how this applies to your setup specifically
This chapter's risk-tiering and usefulness-threshold framework is directly reusable as a lightweight intake template for any new AI feature idea you evaluate, independent of which model or framework you end up using. The build-vs-buy and defensibility sections are most relevant if you're ever evaluating a third-party AI tool or vendor versus building the equivalent capability into your own Obsidian/PKM tooling or other personal projects — worth flagging as an open question below rather than deciding for you.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Keep a running one-line risk-tier note for every AI feature idea you consider (existential / opportunity / hedge).
- [ ] Before prototyping, write a usefulness threshold (quality, latency, cost) you'd require before shipping.
- [ ] When evaluating a vendor/tool, explicitly ask the three Apple-framework questions (critical/complementary, reactive/proactive, dynamic/static).

## Questions / things to decide for your own vault
- Do you want a standing "AI feature intake" template note in your vault based on this chapter's checklist (see Step 8's practical setup guide, to be built once all chapters are done)?
- Should cross-links be added later to your other vault sources that already cover related ground (e.g., [[Hands-On Large Language Models - MOC|Hands-On Large Language Models]] covers tokenization and embeddings in much more technical depth — worth a "see also" once Chapter 2 of this book is written, since Chapter 2 covers the same territory)?

## Practice
- Exercises: [[Chapter 1 - Exercises]] · Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]] · Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the source-wide deck, tagged `#flashcards/ai-engineering/ch1` — see [[AI Engineering - Flashcards]]

## Video
- [The Pragmatic Engineer: AI Engineering with Chip Huyen](https://newsletter.pragmaticengineer.com/p/ai-engineering-with-chip-huyen) — the author's own long-form interview on the book's core arguments, recorded around publication (Feb 2025).

## Sources (external, beyond the original material)
- [Review — Is AI Engineering Book by Chip Huyen worth it? (Javarevisited)](https://medium.com/javarevisited/review-is-ai-engineering-book-by-chip-huyen-worth-it-61e5f435e8ac)
- [Reviewing "AI Engineering" by Chip Huyen (Tensorlabbet)](https://tensorlabbet.com/2025/06/21/review-ai-engineering/)
- [Notes on 'AI Engineering' (Chip Huyen) chapter 1 (Alex Strick)](https://alexstrick.com/posts/2025-01-19-notes-on-ai-engineering-chapter-1.html)
- [What You MUST Know About AI Engineering in 2025 — Chip Huyen (The MAD Podcast)](https://www.mattturck.com/podcast/what-you-must-know-about-ai-engineering-in-2025-chip-huyen-author-of-ai-engineer)
- [The AI Engineering Stack — Gergely Orosz and Chip Huyen](https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack)

## Footnotes
[^1]: Ding, Ning, et al. "Enhancing Chat Language Models by Scaling High-quality Instructional Conversations" (the UltraChat paper), 2023, as cited by Huyen in Chapter 1 of *AI Engineering* (O'Reilly, 2025).

## Claude's pick — what I'd flag as most important
- The single most load-bearing idea in this chapter is the self-supervision mechanism: it's the actual technical reason foundation models could scale (abundant unlabeled text) where earlier supervised ML could not (expensive labels) — everything else in the chapter (use cases, stack, AI-vs-ML-engineering) is downstream of that one fact.
- The "0 to 60 is easy, 60 to 100 is hard" framing (UltraChat quote + LinkedIn anecdote) is the most practically useful single sentence in the chapter for anyone currently excited about a working demo — treat it as a planning constraint, not a motivational quote.
- The Gemini/MMLU CoT@32 story is the chapter's best concrete illustration of why evaluation is uniquely hard with foundation models — worth remembering specifically, since it shows benchmark comparisons can be apples-to-oranges even between two serious, well-resourced labs.

## Related
- Previous: *(none — this is Chapter 1)*
- Next: [[Chapter 2 - Understanding Foundation Models]] *(not yet written)*
- MOC: [[AI Engineering - MOC]] *(not yet built — pending the rest of the book)*
- Cheat Sheet: [[AI Engineering - Cheat Sheet]]
- Cross-reference: [[Hands-On Large Language Models - MOC|Hands-On Large Language Models]] covers tokenization, embeddings, and Transformer internals referenced here in much more technical depth
