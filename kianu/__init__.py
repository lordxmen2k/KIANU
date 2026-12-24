"""KIANU reference implementation of ASAIOVP.

A small, readable implementation of the five rules: an agent-owned key as the
root of identity, claims authored by the agent, every change an entry in an
append-only chain, pre-committed rotation with no recovery path, and a live
check at the moment of an operation.
"""

__version__ = "1.0.0"
