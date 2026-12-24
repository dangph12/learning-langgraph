# learning-langgraph

## Learning roadmap

- 1. Hello graph (covered): Define state, connect nodes, pass messages between nodes, and run the graph with `invoke()`.
- 2. State design (done): Learn how nodes read and update state, how updates replace values by default, and how reducers such as `add_messages` combine updates.
- 3. Control flow: Add conditional routing and loops with clear exit conditions.
- 4. Streaming: Compare `stream_mode="updates"` (node updates) with `"values"` (full state snapshots).
- 5. Tools: Connect a model to tools and use tool nodes and routing to execute selected tools.
- 6. Checkpointing: Save graph state with a checkpointer and use `thread_id` to continue a conversation across invocations.
- 7. Human approval: Pause a graph for review, then resume it with a human-provided decision.
- 8. Memory: Distinguish conversation state for a thread from information shared across threads.
- 9. Composition and parallel work: Split workflows into subgraphs and run independent work in parallel.
- 10. Reliability: Handle failures, add retries where appropriate, and test nodes and graph behavior.
- 11. Capstone: Build a small tool-using assistant with routing, review, persistence, and tests; explore deployment and monitoring after it works locally.
