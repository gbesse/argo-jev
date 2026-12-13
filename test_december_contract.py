import unittest
from pathlib import Path
from unittest.mock import patch
import os
import yaml
class Contract(unittest.TestCase):
    def test_padded_response_is_bounded_even_when_it_is_valid_json(self):
        manifest=yaml.safe_load(Path('workflowtemplate.yaml').read_text())
        script=manifest['spec']['templates'][0]['script']['source']
        class Response:
            def __enter__(self): return self
            def __exit__(self,*args): return False
            def read(self,size):
                return b'{}'+b' '*(size-2)
        with patch.dict(os.environ,{'JEV_THRESHOLD':'0.8','JEV_CONTENT':'fixture','JEV_QUESTION':'test','JEV_API_KEY':'synthetic'}), patch('urllib.request.urlopen',return_value=Response()):
            with self.assertRaisesRegex(ValueError,'Response too large'):
                exec(script,{})
