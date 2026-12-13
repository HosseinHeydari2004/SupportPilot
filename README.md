# SupportPilot

> **Status: Early development** --- SupportPilot is being built as an
> AI-powered customer support assistant. The features and roadmap below
> describe the project direction; they should not be considered
> implemented until they are available in the codebase.

---

<img alt="SupportPilot" src="https://github.com/user-attachments/assets/a3159a76-f27f-40a2-8448-b14266b5db16" />

---


SupportPilot helps businesses handle customer questions using their own
knowledge base. It is designed to retrieve relevant information from
company documents and FAQs, generate evidence-based answers, organize
support requests, and hand unresolved questions over to a human agent.

## Why SupportPilot?

Customer support teams often answer the same questions repeatedly,
search through scattered documentation, and manually sort incoming
requests.

SupportPilot aims to make that workflow more efficient while keeping
human agents in control when a question cannot be answered confidently.

## Planned MVP

-   **Knowledge base:** Upload and manage company documents, FAQs, and
    support guides.
-   **Grounded answers:** Answer customer questions using retrieved
    knowledge-base content.
-   **Source references:** Show the documents or passages used to
    generate an answer.
-   **Ticket classification:** Categorize incoming support requests.
-   **Human handoff:** Escalate unanswered or uncertain questions to a
    human agent.
-   **Management panel:** Review knowledge-base content, conversations,
    and support activity.

## Planned Workflow

1.  A business adds its documents and frequently asked questions.
2.  A customer submits a question.
3.  SupportPilot retrieves relevant information from the knowledge base.
4.  The AI generates an answer grounded in the retrieved content.
5.  If sufficient evidence is unavailable, the request is flagged for
    human support.
6.  The conversation and its outcome can be reviewed by the support
    team.

## Technical Direction

The initial technical direction is:

-   **Language:** Python
-   **API:** FastAPI
-   **Data validation:** Pydantic
-   **AI approach:** Retrieval-Augmented Generation (RAG)
-   **Retrieval:** Dense, keyword-based, and hybrid search
-   **Retrieval quality:** Reranking and evaluation
-   **Testing:** Pytest

Specific models, databases, and infrastructure will be selected as the
implementation evolves.

## Development Roadmap

  -----------------------------------------------------------------------
  Milestone               Scope                   Status
  ----------------------- ----------------------- -----------------------
  M0                      Repository setup and    In progress
                          project foundation      

  M1                      Basic knowledge-base    Planned
                          ingestion and question  
                          answering               

  M2                      Answers with source     Planned
                          references and          
                          insufficient-evidence   
                          handling                

  M3                      Ticket classification   Planned

  M4                      Human escalation        Planned
                          workflow                

  M5                      Conversation history    Planned
                          and management panel    

  M6                      Evaluation, tests, and  Planned
                          deployment setup        
  -----------------------------------------------------------------------

## Getting Started

Setup and installation instructions will be added when the first working
version is ready.

## Project Status

SupportPilot is under active development. The README will be updated as
features become available and the architecture becomes more concrete.

## Contributing

Contribution guidelines will be added when the project is ready to
accept external contributions.

## License

No license has been selected yet.
