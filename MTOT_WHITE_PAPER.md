# Phrase-as-Address

## A Reader-Driven Model for Textual Addressability

## 1. Introduction: What Is Broken About Linking

The Web made documents globally reachable, but not necessarily meaningfully addressable. Most links still point only to whole pages. Fragment identifiers depend on author-supplied markup. Annotation systems often require platform cooperation, browser extensions, or additional infrastructure. When pages move, change, or disappear, links decay. And even when a page remains online, readers often cannot reliably point to the specific passage that matters.

What if the address of a document were not external to the text, but latent within it?

## 2. Lineage: From Trails to Deep Addressability

Vannevar Bush imagined the Memex as a system for building personal trails through recorded knowledge. Douglas Engelbart extended this vision into interactive knowledge work. Ted Nelson pushed further still, arguing for a docuverse of persistent, fine-grained linkage, transclusion, and deep addressability.

Yet these systems generally assumed structure, cooperation, or prior design. Documents had to be prepared, systems had to participate, and addressing depended on infrastructure.

MTOT, Matt's Theory of Text, proposes a more minimal possibility: in many cases, the text itself is enough.

## 3. The MTOT Claim

MTOT proposes that many naturally occurring, non-boilerplate phrases of roughly 8 to 10 words are distinctive enough to identify their source document within the indexed public web.

Under this model, a phrase can function as a practical address.

No author markup is required. No preprocessing is required. No special protocol is required. A reader can take a phrase, search for it in quotes, and often recover the originating document. In this sense, textual distinctiveness becomes locative power.

This is not a claim of formal uniqueness in all cases. MTOT is a practical theory of retrieval, not a metaphysical claim that every phrase has one and only one source. Its force comes from the interaction of two facts:

1. Natural language phrase combinations are often highly distinctive.
2. Modern search engines index enough public text to make such phrases retrievable.

The result is a reader-driven form of deep linking that emerges from the statistical character of language itself.

## 4. Core Properties

MTOT has four defining properties:

- `Reader-driven`: the reader can generate the address without permission from the author or publisher.
- `Text-native`: the address inheres in the wording itself, not in external markup.
- `Infrastructure-light`: no new protocol, archive, or annotation layer is strictly required.
- `Human-usable`: the address is legible, writable, and meaningful to people as well as machines.

This makes MTOT fundamentally different from most web linking schemes, which depend on page structure, platform support, or archival intermediaries.

## 5. Comparison With Other Linking Models

| Model | Who Creates Address | Site Cooperation Required | Structure Dependent | Survives Relocation | Granularity |
| --- | --- | --- | --- | --- | --- |
| Classic URL | Author/publisher | Yes | Yes | Weak | Page |
| Fragment ID (`#section`) | Author/publisher | Yes | Yes | Weak | Section |
| Scroll-to-Text Fragment | Reader/browser | Partial | Somewhat | Medium | Phrase |
| Perma.cc / archive links | Reader/service | Yes, via archive | No | Strong | Page |
| Hypothesis | Reader/service | No, but platform layer required | Variable | Medium | Passage |
| MTOT | Reader | No | No | Medium to strong in practice | Phrase |

MTOT is unusual in that it does not require authors, publishers, or platforms to prepare documents in advance. It treats addressability as an emergent property of language plus indexing.

## 6. Use Cases

MTOT has practical applications anywhere people need to point precisely into documents that were not designed for fine-grained citation.

- `Scholarly citation`: A reader can identify a specific passage even when the source lacks stable anchors.
- `Public discourse`: Journalists, researchers, and critics can cite exact wording rather than entire pages.
- `Annotation`: Readers can create meaningful references without needing an embedded annotation platform.
- `Personal knowledge management`: Notes in systems like Obsidian or Logseq can store phrases as recoverable addresses.
- `AI verification`: Model outputs can be grounded in exact passages rather than coarse page-level citations.

This last use case is increasingly important. As AI systems generate more summaries, claims, and interpretations, users need better ways to ask: where exactly does the source say that? MTOT offers one answer: the passage itself can often serve as the pointer.

## 7. Implementation Examples: Quip and SourceMe

MTOT is not merely theoretical. It has already been explored in practice.

- `Quip` treated quoted text as a shareable locator, pairing a selected phrase with its source context and optional annotation.
- `SourceMe` operationalized phrase-based retrieval as a manual method: take a phrase, search it in quotes, and test whether it uniquely recovers its source.

These tools anticipated a broader class of reader-driven addressing systems later seen in products such as Hypothesis and browser-native text fragments. What distinguishes MTOT is its minimalism: the phrase itself, under ordinary search conditions, may already be enough.

## 8. Limitations

MTOT is a practical heuristic, not an absolute guarantee.

Its success depends on several conditions:

- the source text must be publicly indexed
- the phrase must be sufficiently distinctive
- search engines must preserve and expose phrase-level retrieval
- the text must not be heavily duplicated, templated, OCR-corrupted, or altered

Boilerplate, lyrics, scripture, syndicated copy, legal formulas, and common slogans are obvious weak cases. MTOT is strongest for natural prose, technical writing, essays, correspondence, and other text with high local distinctiveness.

The theory therefore concerns recoverability in practice, not perfect uniqueness in principle.

## 9. Implications

MTOT suggests a different model of hyperlinking on the open web.

Instead of depending entirely on author-supplied structure, readers can generate their own meaningful addresses. Instead of requiring new infrastructure, addressability can emerge from the interaction of text and search. Instead of treating linking as a purely formal property of documents, MTOT treats it as a practical capability available to ordinary users.

This has several implications:

- `Democratized citation`: precise reference no longer depends entirely on publisher design.
- `Resilient textual recall`: when URLs fail or pages move, phrases may still recover the source.
- `Protocol-free linkage`: a lightweight link fabric can exist without universal adoption of a new standard.
- `Human-machine interoperability`: phrase-addresses are usable by readers, search engines, note systems, and AI agents alike.

In this sense, MTOT reframes a document not as a single addressable object, but as a field of potentially addressable language.

## 10. Next Steps

Several paths would make MTOT more rigorous and more useful:

- empirical testing of phrase uniqueness and retrieval rates across corpora
- browser tools that generate phrase-addresses automatically
- integration with note-taking, citation, and verification systems
- hybrid models combining phrase addresses with archival and structural anchors
- formalization as an internet or research proposal

A particularly valuable next step would be measurement: what phrase lengths are most reliable, in what genres, under which search conditions? MTOT is simple enough to test, and the resulting curve would turn intuition into evidence.

## 11. Conclusion

The Web made documents linkable, but it did not fully solve the problem of pointing into meaning. MTOT proposes that in many cases, language itself already contains the answer. A distinctive phrase can function as a reader-generated address: human-legible, infrastructure-light, and surprisingly robust.

The phrase itself can be the link.

## References

- Bush, V. (1945). *As We May Think*.
- Engelbart, D. C. (1962). *Augmenting Human Intellect: A Conceptual Framework*.
- Nelson, T. H. (1981). *Literary Machines*.
- Berners-Lee, T. (1989). *Information Management: A Proposal*.
- Schneider, M. (2003). *MTOT: Phrase-as-Address and the Semantic Web*.
