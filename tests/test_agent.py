from src.agent import classify, run_tool

def test_agent_template():
    c = classify('Please send a reply')
    res = run_tool(c, 'Please send a reply')
    assert 'tool' in res

