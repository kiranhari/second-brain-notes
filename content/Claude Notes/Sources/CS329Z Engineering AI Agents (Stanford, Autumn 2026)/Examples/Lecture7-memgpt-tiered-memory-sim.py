"""
Lecture 7 worked example — a minimal, annotated simulation of MemGPT's
tiered memory hierarchy (Packer et al., "MemGPT: Towards LLMs as Operating
Systems"), as described in Stanford CS329Z Lecture 7.

This is a teaching simulation of the *data-flow logic* MemGPT describes:
    - working context   : a small, directly-editable dict of "active facts"
    - FIFO message queue : the conversation history, fixed capacity
    - recall storage     : evicted messages, looked up by EXACT substring
                            match (the lecture is explicit that MemGPT does
                            exact string lookup here, not embeddings)
    - archival storage   : a list of long-term documents, looked up by a
                            toy keyword-overlap "similarity" score standing
                            in for a real vector database

No LLM calls, no real vector DB. It exists to make the *shape* of the three
storage tiers, and why MemGPT needs all three, concrete before wiring up a
real implementation (e.g. Letta, MemGPT's own successor project).

Run: python3 -I Lecture7-memgpt-tiered-memory-sim.py
"""

from dataclasses import dataclass, field


@dataclass
class TieredMemory:
    fifo_capacity: int = 3
    working_context: dict = field(default_factory=dict)
    fifo_queue: list = field(default_factory=list)
    recall_storage: list = field(default_factory=list)   # list of raw strings
    archival_storage: list = field(default_factory=list)  # list of raw strings

    # --- working context: directly tool-editable, as MemGPT's LLM does ---
    def write_working_context(self, key: str, value: str) -> None:
        """Write or replace a fact in working context (a tool call in MemGPT)."""
        self.working_context[key] = value

    # --- FIFO queue: ordinary conversation history, evicts oldest first ---
    def add_message(self, message: str) -> None:
        self.fifo_queue.append(message)
        while len(self.fifo_queue) > self.fifo_capacity:
            evicted = self.fifo_queue.pop(0)
            self.recall_storage.append(evicted)

    # --- recall storage: exact substring lookup only, per the lecture ---
    def search_recall(self, term: str) -> list:
        return [m for m in self.recall_storage if term.lower() in m.lower()]

    # --- archival storage: explicit write, similarity-style search ---
    def write_archival(self, document: str) -> None:
        self.archival_storage.append(document)

    def search_archival(self, query: str, top_k: int = 1) -> list:
        """Toy stand-in for vector similarity: rank by shared-word overlap."""
        query_words = set(query.lower().split())

        def score(doc: str) -> int:
            return len(query_words & set(doc.lower().split()))

        ranked = sorted(self.archival_storage, key=score, reverse=True)
        return ranked[:top_k]


def main() -> None:
    mem = TieredMemory(fifo_capacity=3)

    # --- The lecture's own birthday / breakup example ---
    mem.add_message("How was your day today?")
    mem.add_message("Fun, my boyfriend James baked me a birthday cake.")
    # The model decides this is worth keeping in working context (a tool call):
    mem.write_working_context("relationship", "User's boyfriend is James.")
    mem.write_working_context("birthday", "Today is the user's birthday.")

    mem.add_message("Oh wow, happy birthday!")
    mem.add_message("Did you do anything to celebrate? Yeah, we went to Six Flags!")
    mem.add_message("That's awesome, hope you had a blast.")
    mem.add_message("Any plans for next weekend?")
    mem.add_message("Not sure yet, maybe just relax at home.")
    # Further messages push the queue (capacity 3) past its limit -> the
    # Six Flags message eventually gets evicted into recall storage too.
    assert len(mem.fifo_queue) == 3, "FIFO queue should hold at most 3 messages"
    assert mem.recall_storage, "oldest messages should have been evicted to recall storage"

    # Later: "How is James doing on Valentine's Day?" -> "James and I broke up."
    # MemGPT *replaces* the stale working-context fact rather than appending:
    mem.write_working_context("relationship", "User and James broke up.")
    assert mem.working_context["relationship"] == "User and James broke up."

    # Recall storage lookup: exact string match, per the lecture's Q&A
    # ("the LLM decided Six Flags was the entity it wanted to look up... an
    # exact text match search over the recall storage").
    hits = mem.search_recall("Six Flags")
    print("Recall storage search for 'Six Flags':", hits)
    assert hits, "exact-substring search should find the evicted Six Flags message"

    # A paraphrase does NOT match -- this is the concrete reason recall
    # storage is exact-match rather than embedding-based in MemGPT.
    paraphrase_hits = mem.search_recall("amusement park")
    print("Recall storage search for 'amusement park' (paraphrase):", paraphrase_hits)
    assert not paraphrase_hits, "exact-match recall storage should NOT find a paraphrase"

    # Archival storage: the lecture's Nobel Prize example, with pagination
    mem.write_archival("Wilhelm Rontgen won the first Nobel Prize in Physics in 1901.")
    mem.write_archival("Marie Curie won the Nobel Prize in Physics in 1903.")
    mem.write_archival("The user's favorite color is gray.")

    top_hit = mem.search_archival("first Nobel Prize in physics", top_k=1)
    print("Archival storage top hit for 'first Nobel Prize in physics':", top_hit)
    assert "Rontgen" in top_hit[0], "keyword-overlap search should surface the Rontgen fact first"

    print("\nAll assertions passed: tiered memory simulation behaves as described in Lecture 7.")


if __name__ == "__main__":
    main()
