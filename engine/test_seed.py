import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import seed


class Desk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        seed.PATH = Path(tmp.name) / "desk.json"
        seed.DB = seed.init()
        seed.DB['turn'] = 1

    def test_graph(self):
        seed.validate(seed.DB['graph'])
        k = 'lifehacks.14477'
        seed.report('one', k, 'same')
        seed.report('one', k, 'same')
        self.assertEqual(seed.tally(k)['same'], 1)
        links = [x for x in seed.DB['graph']['records'].values() if x['kind']=='transfer']
        self.assertTrue(links[0]['extensions']['seed.checkBoundary'])
        seed.report('one', k, 'undo')
        self.assertFalse(links[0]['extensions']['seed.checkBoundary'])
        for i in range(4):
            seed.report(str(i), k, 'better')
        self.assertFalse(seed.relevant(k))
        self.assertTrue(seed.report('late', k, 'worse')['closed'])
        seed.validate(seed.init()['graph'])

    def test_skip(self):
        c = seed.select('me', [], 'music')
        self.assertIsNone(seed.select('me', [c['id']], 'music'))
        self.assertEqual(seed.DB['reports'], {})

    @patch('seed.fetch')
    def test_ingestion(self, fetch):
        question = dict(question_id=999, title='How do I keep track of garden tools?',
                        link='https://gardening.stackexchange.com/q/999',accepted_answer_id=1000)
        answer = dict(answer_id=1000, body='Keep a tool rack by the garden gate.')
        draft = dict(problem='Lost tools',action='Keep tools near the gate.',
                     condition='One gate',ask='Did a rack by your gate reduce lost tools?',
                     pattern='retain',why='Tools stay close to use.',limit='Other gates exist.',
                     check='Compare tools left out.',risk='Block the gate.')
        fetch.side_effect=[dict(items=[question]),dict(models=[dict(name='test')]),
                           dict(items=[answer]),dict(response=json.dumps(draft)),
                           dict(response='{"keep":true}')]
        with patch.dict(seed.os.environ,{'SEED_MODEL':''}):
            seed.research()
        self.assertIn('gardening.999',seed.DB['cards'])
        self.assertIn('lifehacks.2469.to.gardening.999',seed.DB['graph']['records'])
        seed.validate(seed.init()['graph'])
        fetch.side_effect=[dict(response=json.dumps({**draft,'ask':'What is a rack?'}))]
        self.assertIsNone(seed.extract('test','title','answer'))
        fetch.side_effect=[dict(response=json.dumps(draft)),dict(response='{"keep":false}')]
        self.assertIsNone(seed.extract('test','title','answer'))


if __name__ == '__main__':
    unittest.main()
