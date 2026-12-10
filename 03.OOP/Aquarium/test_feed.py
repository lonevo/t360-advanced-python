import pytest
from Fish import Fish   

def test_feed():
    goldfish = Fish("goldfish", 8)
    goldfish.feed(20)
    assert goldfish.hungry()

    