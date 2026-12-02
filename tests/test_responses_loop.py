"""Offline contract test for actual Responses function/tool loop using a fake SDK client.

No live API call and no dependency on the OpenAI SDK installation.
"""
import os
import sys
import types
import unittest
from unittest.mock import patch
from runtime import run_responses_agent

class ResponsesLoopContract(unittest.TestCase):
    def test_real_tool_loop_sdk_contract(self):
        call=types.SimpleNamespace(type='function_call',name='mock_lookup',arguments='{"id":"X-1"}',call_id='call_123')
        first=types.SimpleNamespace(id='resp1',output=[call],output_text='',usage=None)
        second=types.SimpleNamespace(id='resp2',output=[],output_text='Order found',usage=None)
        made=[]
        class FakeResponses:
            def create(self,**kwargs):
                made.append(kwargs)
                return [first,second][len(made)-1]
        class FakeOpenAI:
            def __init__(self):self.responses=FakeResponses()
        sdk=types.ModuleType('openai')
        sdk.OpenAI=FakeOpenAI
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-key'}),patch.dict(sys.modules,{'openai':sdk}):
            result=run_responses_agent(
                user_message='Find order X-1',instructions='Test',
                definitions=[],dispatch=lambda n,a:{'status':'found','order':a['id']},
                snapshot=lambda:{'ok':True},model='mock-model')
        self.assertEqual(result.answer,'Order found')
        self.assertEqual(result.events[0]['result']['status'],'found')
        self.assertEqual(made[1]['previous_response_id'],'resp1')
        self.assertEqual(made[1]['input'][0]['call_id'],'call_123')
        self.assertTrue(made[1]['input'][0]['output'].startswith('{'))

if __name__=='__main__':unittest.main()
