import pathlib
import unittest
import yaml

class ArgoTest(unittest.TestCase):
    def test_workflow_contract(self):
        template = yaml.safe_load(pathlib.Path('workflowtemplate.yaml').read_text())
        self.assertEqual('WorkflowTemplate',template['kind'])
        outputs = template['spec']['templates'][0]['outputs']['parameters']
        self.assertEqual(['route','probability'],[x['name'] for x in outputs])
